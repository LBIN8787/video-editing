"""Narration + interview audio on one track.
ENGINE=edge (free draft, ko-KR-InJoonNeural) or ENGINE=el (final, ElevenLabs direct API, key from ELEVENLABS_API_KEY).
A scene with "bite" plays the clip's own audio (loudness-matched) and shows its Korean subtitle lines.
Outputs: timeline.json, narration.wav (the other engine's copy is kept as *_edge.* / *_el.*)."""
import asyncio, base64, hashlib, json, os, re, shutil, subprocess as sp, time, urllib.request, wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
SR = 48000
ENGINE = os.environ.get('ENGINE', 'edge')
SPECIAL = [('HBM3E', '에이치비엠 쓰리 이'), ('HBM4E', '에이치비엠 포 이'), ('HBM5', '에이치비엠 파이브'), ('HBM', '에이치비엠'), ('ID1', '아이디 원'),
           ('SK하이닉스', '에스케이 하이닉스'), ('CEO', '씨이오'), ('PC', '피씨'), ('AI', '에이아이'), ('UBS', '유비에스'), ('RBC', '알비씨'),
           ('6월', '유월'), ('10월', '시월'), ('−', '마이너스 '), ('~', '에서 ')]
D = '영일이삼사오육칠팔구'


def sino(n):
    """1..9999 sino-Korean, 일 dropped before 십·백·천"""
    out = ''
    for v, u in ((1000, '천'), (100, '백'), (10, '십')):
        q, n = divmod(n, v)
        if q:
            out += ('' if q == 1 else D[q]) + u
    if n:
        out += D[n]
    return out


def num(m):
    t = m.group(0).replace(',', '')
    if '.' in t:
        a, b = t.split('.')
        return (sino(int(a)) if int(a) else '영') + ' 점 ' + ''.join(D[int(c)] for c in b)
    v = int(t)
    if v == 0:
        return '영'
    parts = []
    for unit, size in (('억', 10**8), ('만', 10**4)):
        q, v = divmod(v, size)
        if q:
            parts.append(sino(q) + unit)
    if v:
        parts.append(sino(v))
    return ' '.join(parts)


def spoken(t):
    for a, b in SPECIAL:
        t = t.replace(a, b)
    t = re.sub(r'(\d)%', r'\1 퍼센트', t)
    t = re.sub(r'\d[\d,]*(?:\.\d+)?', num, t)
    assert not re.search(r'\d', t), ('숫자 발음 미지정', t)
    return t


def chunks(sentence, limit=24):
    out, cur = [], ''
    for word in sentence.split(' '):
        nxt = (cur + ' ' + word).strip()
        if len(nxt) > limit and cur:
            out.append(cur); cur = word
        else:
            cur = nxt
        if cur.endswith(',') and len(cur) >= limit * 0.45:
            out.append(cur); cur = ''
    if cur:
        out.append(cur)
    return out


def pcm_of(src, extra=()):
    return sp.run(['ffmpeg', '-loglevel', 'error', *extra, '-i', str(src), '-ar', str(SR), '-ac', '1', '-f', 's16le', '-'],
                  capture_output=True, check=True).stdout


# ---------- edge (draft): one clip per sentence, caption cuts by character share ----------
def edge_tts(text):
    A = HERE / 'audio_edge'; A.mkdir(exist_ok=True)
    path = A / (hashlib.sha256(('ko-KR-InJoonNeural' + text).encode()).hexdigest()[:16] + '.pcm')
    if not path.exists():
        import edge_tts as et

        async def go():
            buf = bytearray()
            async for x in et.Communicate(text, voice='ko-KR-InJoonNeural').stream():
                if x['type'] == 'audio':
                    buf.extend(x['data'])
            return buf
        for trial in range(5):
            try:
                buf = asyncio.run(go()); assert len(buf) > 2000; break
            except Exception as e:
                print('retry', trial, e); time.sleep(2 ** trial)
        mp3 = path.with_suffix('.mp3'); mp3.write_bytes(buf)
        path.write_bytes(sp.run(
            ['ffmpeg', '-loglevel', 'error', '-i', str(mp3), '-af',
             'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse',
             '-ar', str(SR), '-ac', '1', '-f', 's16le', '-'], capture_output=True, check=True).stdout)
    raw = path.read_bytes(); dur = len(raw) / 2 / SR
    return raw, None, dur


# ---------- ElevenLabs (final) ----------
VOICE = '0mlAtfsvMzFpppUuNWkV'          # Teo, ch-market-daily
MODEL = 'eleven_v4_turbo'
SET = dict(stability=0.55, similarity_boost=0.75, style=0.0, speed=1.0)


def el_tts(text, prev, nxt):
    A = HERE / 'audio_el'; A.mkdir(exist_ok=True)
    key = hashlib.sha256(json.dumps([VOICE, MODEL, SET, text, prev, nxt], ensure_ascii=False).encode()).hexdigest()[:16]
    js = A / f'{key}.json'
    if not js.exists():
        body = json.dumps(dict(text=text, model_id=MODEL, language_code='ko', voice_settings=SET,
                               previous_text=prev or None, next_text=nxt or None)).encode()
        for trial in range(5):
            try:
                req = urllib.request.Request(
                    f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128',
                    data=body, headers={'xi-api-key': os.environ['ELEVENLABS_API_KEY'], 'Content-Type': 'application/json'})
                r = json.load(urllib.request.urlopen(req, timeout=120)); break
            except Exception as e:
                print('retry', trial, e); time.sleep(2 ** trial)
        else:
            raise RuntimeError(text)
        mp3 = js.with_suffix('.mp3'); mp3.write_bytes(base64.b64decode(r['audio_base64']))
        js.with_suffix('.pcm').write_bytes(pcm_of(mp3))
        js.write_text(json.dumps(r['alignment'], ensure_ascii=False), 'utf8')
    return js.with_suffix('.pcm').read_bytes(), json.loads(js.read_text('utf8'))


def bite_pcm(s):
    b = s['bite']; src = Path(json.loads((HERE / 'scenes.json').read_text('utf8'))['root']) / b['file']
    return sp.run(['ffmpeg', '-loglevel', 'error', '-ss', f"{b['from']:.3f}", '-t', f"{b['to'] - b['from']:.3f}", '-i', str(src),
                   '-af', 'loudnorm=I=-19:TP=-2:LRA=11', '-ar', str(SR), '-ac', '1', '-f', 's16le', '-'],
                  capture_output=True, check=True).stdout


def main():
    d = json.loads((HERE / 'scenes.json').read_text('utf8'))
    flat = [sent for s in d['scenes'] for sent in s['say']]
    spk = [' '.join(spoken(c) for c in chunks(x)) for x in flat]
    pcm = bytearray(); t = 0.0; rows = []; k = 0

    def pad(sec):
        nonlocal t
        n = int(round(sec * SR)); pcm.extend(b'\0\0' * n); t += n / SR
    for s in d['scenes']:
        start = t; cues = []; sents = []
        if 'bite' in s:
            b = s['bite']; raw = bite_pcm(s)
            n = int(round((b['to'] - b['from']) * SR)) * 2
            raw = raw[:n] + b'\0' * max(0, n - len(raw))
            pad(0.15); base = t
            pcm.extend(raw); t += len(raw) / 2 / SR
            subs = b['subs']
            for j, (at, text) in enumerate(subs):
                end = subs[j + 1][0] - 0.05 if j + 1 < len(subs) else b['to']
                lines = chunks(text, 26); w = [len(x) for x in lines]; a = at
                for line, x in zip(lines, w):
                    z = a + (end - at) * x / sum(w)
                    cues.append(dict(text=line, start=round(base + a - b['from'], 3), end=round(base + z - b['from'], 3))); a = z
            pad(0.15)
        else:
            pad(0.35 if s['kind'] != 'G01' else 0.6)
            for sent in s['say']:
                lines = chunks(sent); parts = [spoken(c) for c in lines]
                if ENGINE == 'el':
                    raw, al = el_tts(spk[k], spk[k - 1] if k else '', spk[k + 1] if k + 1 < len(spk) else '')
                    st, en = al['character_start_times_seconds'], al['character_end_times_seconds']
                    a0 = max(0., st[0] - 0.04); a1 = min(len(raw) / 2 / SR, en[-1] + 0.12)
                    cuts = [a0]; pos = 0
                    for p in parts[:-1]:
                        pos += len(p)
                        cuts.append((en[pos - 1] + st[min(pos + 1, len(st) - 1)]) / 2); pos += 1
                    cuts.append(a1)
                    seg = raw[int(a0 * SR) * 2:int(a1 * SR) * 2]
                else:
                    seg, _, dur = edge_tts(spk[k])
                    w = [len(p) for p in parts]; acc = 0; cuts = [0.0]
                    for x in w:
                        acc += x; cuts.append(dur * acc / sum(w))
                    a0 = 0.0
                k += 1
                base = t; sents.append(round(t - start, 3))
                pcm.extend(seg); t += len(seg) / 2 / SR
                for j, line in enumerate(lines):
                    cues.append(dict(text=line, start=round(base + cuts[j] - a0, 3), end=round(base + cuts[j + 1] - a0, 3)))
                pad(0.3)
            pad(0.45 if s['kind'] != 'G01' else 0.7)
        if s is d['scenes'][-1]:
            pad(2.0)
        rows.append(dict(id=s['id'], start=round(start, 3), end=round(t, 3), cues=cues, sents=sents))
    for r in rows:
        r['frames'] = round(r['end'] * 30) - round(r['start'] * 30)
    with wave.open(str(HERE / 'narration.wav'), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(bytes(pcm))
    (HERE / 'timeline.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1), 'utf8')
    for f in ('timeline.json', 'narration.wav'):
        shutil.copy(HERE / f, HERE / f.replace('.', f'_{ENGINE}.'))
    print(ENGINE, f'{k} sentences, {t / 60:.0f}m{t % 60:04.1f}s')


main()
