"""ASIC·SRAM 이 든 문장만 ElevenLabs 로 다시 녹음해 기존 박자 녹음에 끼워 넣는다 (2026-12-05).
사용: python splice.py <프로젝트 폴더> [--dry]"""
import json, re, sys, subprocess, shutil, tempfile
from pathlib import Path
sys.path.insert(0, '.')
import yaml
from ytflow.stages.media import _elevenlabs

proj = Path(sys.argv[1]); dry = '--dry' in sys.argv
ch = yaml.safe_load(open('channels/ch-market-daily/channel.yaml', encoding='utf-8'))['tts']
pron, ec = ch['pronounce'], ch['elevenlabs']
josa = r"(?: (?=(?:이|가|은|는|을|를|의|과|와|도|만|으로|로|에서|에|이라|이다|입니다)(?![가-힣])))?"
def spoken(t):
    for k in sorted(pron, key=len, reverse=True):
        t = re.sub(rf"(?<![A-Za-z]){re.escape(k)}(?![A-Za-z0-9]){josa}", pron[k], t)
    return t
tag = f"\n#voice={ec['voice_id']}"
spec = json.load(open(proj / '02_script/hybrid.json', encoding='utf-8'))
vdir = proj / '03_voice'
tmp = Path(tempfile.mkdtemp(dir=vdir, prefix='splice-'))
def ff(*a): subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', *a], check=True)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(f)],capture_output=True,text=True).stdout)
total = 0
for sc in spec['scenes']:
    for k, b in enumerate(sc['beats']):
        say = b['say']; sp = spoken(say)
        if sp == say: continue
        key = f"{sc['id']:03d}_{k}"
        mp3, side, al = vdir/f'hb_{key}.mp3', vdir/f'hb_{key}.txt', vdir/f'hb_{key}.align.json'
        assert side.read_text(encoding='utf-8') == say + tag, key   # 지금 녹음이 이 대사의 EL 녹음인지
        a = json.load(open(al, encoding='utf-8')); chars = ''.join(a['characters'])
        assert chars == say, (key, chars[:40])
        S, E = a['character_start_times_seconds'], a['character_end_times_seconds']
        # 문장 경계: . ? ! 뒤 공백
        bounds = [0] + [m.end() for m in re.finditer(r'(?<=[.?!])\s+', say)] + [len(say)]
        sents = [(bounds[i], bounds[i+1]) for i in range(len(bounds)-1)]
        L = dur(mp3); parts = []
        for i, (s0, s1) in enumerate(sents):
            text = say[s0:s1].strip()
            # 잘라낼 시각: 앞 문장 끝과 이 문장 시작의 가운데
            t0 = 0.0 if i == 0 else (E[sents[i][0]-1 - (len(say[s0-1::-1]) - len(say[s0-1::-1].lstrip())) if False else _prev_end(s0)] if False else None)
            parts.append((s0, s1, text))
        def first_char(s0):
            j = s0
            while j < len(say) and say[j].isspace(): j += 1
            return j
        def last_char(s1):
            j = s1 - 1
            while j > 0 and say[j].isspace(): j -= 1
            return j
        cuts = [0.0]
        for i in range(1, len(sents)):
            cuts.append((E[last_char(sents[i-1][1])] + S[first_char(sents[i][0])]) / 2)
        cuts.append(L)
        files = []; nchars = 0
        for i, (s0, s1, text) in enumerate(parts):
            out = tmp / f'{key}_{i}.wav'
            if spoken(text) == text:
                ff('-i', str(mp3), '-ss', f'{cuts[i]:.3f}', '-to', f'{cuts[i+1]:.3f}', '-ar', '44100', '-ac', '1', str(out))
            else:
                nchars += len(spoken(text))
                lead = S[first_char(s0)] - cuts[i]; tail = cuts[i+1] - E[last_char(s1)]
                if dry:
                    print(f'  {key}#{i} 다시: {spoken(text)}'); files.append(None); continue
                new = tmp / f'{key}_{i}.mp3'
                _elevenlabs(spoken(text), new, ec)
                ff('-i', str(new), '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,'
                   f'adelay={int(max(lead,0.05)*1000)},apad=pad_dur={max(tail,0.05):.3f}', '-ar', '44100', '-ac', '1', str(out))
            files.append(out)
        total += nchars
        print(key, f'문장 {len(parts)} 중 다시 {sum(1 for p in parts if spoken(p[2])!=p[2])} · {nchars}자')
        if dry: continue
        lst = tmp / f'{key}.txt'
        lst.write_text(''.join(f"file '{f.as_posix()}'\n" for f in files), encoding='utf-8')
        shutil.copy2(mp3, tmp / f'hb_{key}.orig.mp3')
        ff('-f', 'concat', '-safe', '0', '-i', str(lst), '-c:a', 'libmp3lame', '-b:a', '128k', '-ar', '44100', str(mp3))
        al.unlink(); (vdir/f'hb_{key}.wav').unlink(missing_ok=True); (vdir/f'hb_{key}.words.json').unlink(missing_ok=True)
        side.write_text(say + tag + "\n#spoken=" + sp, encoding='utf-8')
print('합계', total, '자', '(dry)' if dry else '', '· 원본 보관', tmp)
