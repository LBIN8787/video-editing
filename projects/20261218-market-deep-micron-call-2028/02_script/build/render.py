"""마이크론 심층 렌더: V:* = HyperFrames 시각화(viz.py), G01 = 랩 장 표지 → 자막(원음은 영어+한글) → final.mp4
python render.py            (REDO=S21,Q01 로 특정 장면만 다시, ONLY=S21 로 그 장면만)"""
import json, os, subprocess as sp, sys, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LAB = ROOT / 'lab'; sys.path.insert(0, str(LAB)); sys.path.insert(0, str(HERE))
import viz

HF = Path('D:/ytflow/video-editing/tools/hyperframes/node_modules/.bin/hyperframes.cmd')
d = json.loads((HERE / 'scenes.json').read_text('utf8'))
tl = {r['id']: r for r in json.loads((HERE / 'timeline.json').read_text('utf8'))}
SEG = HERE / 'segments'; SEG.mkdir(exist_ok=True)
WORK = HERE / 'hf'; WORK.mkdir(exist_ok=True)
REDO = set(filter(None, os.environ.get('REDO', '').split(',')))
ONLY = set(filter(None, os.environ.get('ONLY', '').split(',')))
prior = json.loads((HERE / 'receipts.json').read_text('utf8')) if (HERE / 'receipts.json').exists() else {}

with wave.open(str(HERE / 'narration.wav')) as w:
    SR = w.getframerate(); AUD = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768


def rms30(a, b):
    """원음 구간 음량, 30fps, 0..1"""
    x = AUD[int(a * SR):int(b * SR)]
    n = int(len(x) / SR * 30)
    v = np.array([np.sqrt(np.mean(x[int(i * SR / 30):int((i + 1) * SR / 30)] ** 2) + 1e-9) for i in range(n)])
    return [float(x) for x in np.clip(v / (np.percentile(v, 95) + 1e-6), 0, 1)]


def env():
    return dict(os.environ, HYPERFRAMES_NO_TELEMETRY='1')


def render_v(s, out, n):
    r = tl[s['id']]; dur = n / 30
    bite = None
    if s['kind'] == 'V:bite':
        b = s['bite']; st = r['start'] + 0.15
        bite = (None, [0.0] * 5 + rms30(st, st + b['to'] - b['from']))
    T = r.get('sents') or [0.0]
    work = viz.build(s, T, dur, WORK / s['id'], bite)
    c = sp.run([str(HF), 'check', '--json'], cwd=work, env=env(), capture_output=True, text=True, encoding='utf-8', errors='replace')
    issues = []
    try:
        js = json.loads(c.stdout[c.stdout.find('{'):])
        for sec in ('lint', 'runtime', 'layout', 'contrast'):
            for f in (js.get(sec) or {}).get('findings') or []:
                if f.get('severity') == 'error':
                    issues.append(f"{sec}/{f.get('code')}: {(f.get('message') or '')[:140]}")
    except Exception:
        issues.append('check 출력 해석 실패')
    rr = sp.run([str(HF), 'render', '--quality', 'looks', '--fps', '30', '--quiet', '-o', str(out)], cwd=work, env=env(),
                capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=1800)
    if rr.returncode or not out.exists():
        raise RuntimeError(f"{s['id']} render failed: {(rr.stderr or rr.stdout)[-400:]}")
    return dict(engine='hyperframes', frames=n, check_errors=issues)


def render_g(s, out, n):
    from orchestration import market_cpu_graphics as g
    p = dict(g.registry()['types'][s['kind']]['sample'])
    p.update(s['params']); p.update(chapter=s['chapter'], section=s['section'], source=s['source'])
    if s['kind'] == 'G01':
        p['title'] = s['section']
    if 'media' in s['params']:
        p['media'] = str(Path(d['media_dir']) / s['params']['media'])
    p.pop('beats', None)
    rc = g.render(s['kind'], p, out, n)
    return dict(engine='lab-' + s['kind'], frames=n, receipt=str(rc)[:200])


def fix_len(out, n):
    """정확히 n 프레임 (HyperFrames 끝 프레임 반올림 보정)"""
    q = sp.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', str(out)],
               capture_output=True, text=True).stdout.strip()
    m = int(q or 0)
    if m == n:
        return m
    tmp = out.with_suffix('.fix.mp4')
    sp.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(out), '-vf', f'tpad=stop_mode=clone:stop={max(0, n - m)},trim=end_frame={n},setpts=N/30/TB',
            '-r', '30', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-an', str(tmp)], check=True)
    tmp.replace(out)
    return m


def job(s):
    out = SEG / f"{s['id']}.mp4"
    n = tl[s['id']]['frames']
    if s['id'] not in REDO and out.exists() and prior.get(s['id'], {}).get('frames') == n:
        return s['id'], prior[s['id']]
    if out.exists():
        out.unlink()
    rc = render_v(s, out, n) if s['kind'].startswith('V:') else render_g(s, out, n)
    rc['raw_frames'] = fix_len(out, n)
    print(s['id'], s['kind'], n, rc.get('check_errors', ''), flush=True)
    return s['id'], rc


todo = [s for s in d['scenes'] if not ONLY or s['id'] in ONLY]
receipts = dict(prior)
with ThreadPoolExecutor(int(os.environ.get('PAR', '3'))) as ex:
    for k, v in ex.map(job, todo):
        receipts[k] = v
        (HERE / 'receipts.json').write_text(json.dumps(receipts, ensure_ascii=False, indent=1, default=str), 'utf8')
if ONLY:
    sys.exit(0)


def ts(x):
    c = round(x * 100); return f"{c//360000}:{c//6000%60:02d}:{c//100%60:02d}.{c%100:02d}"


head = (LAB / 'orchestration/assets/market_design/classic-header.ass').read_text('utf-8-sig').rstrip('\n')
allc = [c for s in d['scenes'] for c in tl[s['id']]['cues']]
ev = []
for j, c in enumerate(allc):
    end = c['end'] + 0.08
    if j + 1 < len(allc):
        end = min(end, allc[j + 1]['start'])
    ev.append(f"Dialogue: 0,{ts(c['start'])},{ts(end)},Sub,,0,0,0,,{c['text']}")
(HERE / 'captions.ass').write_text(head + '\n' + '\n'.join(ev) + '\n', 'utf8')

# 원음 구간 영어 줄: 원본 받아쓰기(large-v3 다시 받아쓴 구간, src/bites_lv3.json)의 단어 시각을 최종 위치로 옮김
W = json.loads((ROOT / 'src/bites_lv3.json').read_text('utf8'))
spans, W2 = [], {}
for s in d['scenes']:
    if 'bite' not in s:
        continue
    q = s['id']; b = s['bite']; st = tl[q]['start'] + 0.15
    W2[q] = [[a - b['from'] + st, z - b['from'] + st, t] for a, z, t in W[q] if b['from'] - 0.3 <= a < b['to']]
    spans.append(dict(id=q, start=round(st, 3), end=round(st + b['to'] - b['from'], 3)))
(HERE / 'qa').mkdir(exist_ok=True)
(HERE / 'qa/bite_words.json').write_text(json.dumps(W2, ensure_ascii=False), 'utf8')
(HERE / 'bites.json').write_text(json.dumps(dict(bites=spans), ensure_ascii=False, indent=1), 'utf8')
sp.run([sys.executable, str(HERE / 'bilingual.py'), 'captions.ass', 'bites.json', 'captions_bi.ass'], cwd=HERE, check=True)

(HERE / 'concat.txt').write_text(''.join(f"file 'segments/{s['id']}.mp4'\n" for s in d['scenes']), 'utf8')
fonts = 'E\\:/ytflow-local/runner/ytflow/assets/fonts'
sp.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'concat.txt', '-i', 'narration.wav',
        '-vf', f"ass=captions_bi.ass:fontsdir='{fonts}'", '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p',
        '-r', '30', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', 'final.mp4'], cwd=HERE, check=True)
print('final.mp4')
