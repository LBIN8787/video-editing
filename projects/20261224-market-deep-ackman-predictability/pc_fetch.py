"""PC 에서 한 번 실행: 애크먼 원음 구간·받아쓰기·정지 화면·무료 목소리를 pc_out/ 에 8MB 이하 zip 으로 만든다.
python pc_fetch.py [--video 이미_받은_영상.mp4] [--out pc_out]
필요: yt-dlp, ffmpeg, faster-whisper, edge-tts (ytflow 제작 런타임에 있음)"""
import argparse, asyncio, hashlib, json, subprocess as sp, sys, zipfile
from pathlib import Path
H = Path(__file__).resolve().parent
ap = argparse.ArgumentParser(); ap.add_argument('--video'); ap.add_argument('--out', default=str(H / 'pc_out'))
a = ap.parse_args(); O = Path(a.out); O.mkdir(parents=True, exist_ok=True)
URL = 'https://www.youtube.com/watch?v=DDNt5vKpK9Y'
S = json.loads((H / 'scenes.json').read_text('utf8'))['scenes']
B = [(s['id'], s['bite']['from'], s['bite']['to']) for s in S if s.get('bite')]
PAD = 6.0
run = lambda *c: sp.run([str(x) for x in c], check=True)
# 1) 원본 (영어 원음 트랙)
vid = Path(a.video) if a.video else O / 'source.mp4'
if not vid.exists():
    run(sys.executable, '-m', 'yt_dlp', '-f', 'bv*[height<=1080][ext=mp4]+ba[language^=en]/bv*[height<=1080]+ba[language^=en]/bv*[height<=1080]+ba/b',
        '--merge-output-format', 'mp4', '-o', vid, URL)
# 2) 원음 구간 (앞뒤 6초 여유) · 정지 화면 (구간 안 8초마다)
for d in ('audio', 'frames', 'voice'): (O / d).mkdir(exist_ok=True)
for i, f, t in B:
    run('ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{f - PAD:.3f}', '-t', f'{t - f + 2 * PAD:.3f}', '-i', vid, '-vn', '-ac', '1', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', O / f'audio/{i}.m4a')
    x = f + 1
    while x < t:
        run('ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{x:.2f}', '-i', vid, '-frames:v', '1', '-vf', 'scale=1920:-2', '-q:v', '3', O / f'frames/{i}_{int(x)}.jpg'); x += 8
# 3) 받아쓰기: 단어 시각은 구간 파일 기준 초
from faster_whisper import WhisperModel
m = WhisperModel('medium.en', device='cpu', compute_type='int8'); W = {}
for i, f, t in B:
    seg, _ = m.transcribe(str(O / f'audio/{i}.m4a'), language='en', word_timestamps=True)
    W[i] = [[round(w.start, 3), round(w.end, 3), w.word] for g in seg for w in g.words]
(O / 'words.json').write_text(json.dumps(dict(pad=PAD, bites={i: [f, t] for i, f, t in B}, words=W), ensure_ascii=False), 'utf8')
# 4) 무료 목소리 (edge, 기본 속도·높이): 문장마다 한 파일, 이름 = 키
import edge_tts
L = json.loads((H / 'pc_voice_lines.json').read_text('utf8'))
async def say():
    for k, txt in L['lines'].items():
        p = O / f'voice/{k}.mp3'
        for n in range(5):
            if p.exists() and p.stat().st_size > 2000: break
            try: await edge_tts.Communicate(txt, voice=L['voice']).save(str(p))
            except Exception as e: print('다시', n, e); await asyncio.sleep(2 ** n)
asyncio.run(say())
miss = [k for k in L['lines'] if not (O / f'voice/{k}.mp3').exists()]
assert not miss, ('목소리 빠짐', miss)
# 5) 8MB 이하 zip + 목록
man = {}
for kind in ('audio', 'frames', 'voice'):
    n, size, z = 0, 0, None
    for p in sorted((O / kind).iterdir()):
        if z is None or size + p.stat().st_size > 8_000_000:
            if z: z.close()
            n += 1; size = 0; z = zipfile.ZipFile(O / f'ackman_{kind}_{n}.zip', 'w', zipfile.ZIP_STORED)
        z.write(p, p.name); size += p.stat().st_size
    if z: z.close()
for p in sorted(O.glob('ackman_*.zip')) + [O / 'words.json']:
    man[p.name] = dict(size=p.stat().st_size, sha256=hashlib.sha256(p.read_bytes()).hexdigest())
(O / 'manifest.json').write_text(json.dumps(man, indent=1), 'utf8')
print(json.dumps(man, indent=1))
