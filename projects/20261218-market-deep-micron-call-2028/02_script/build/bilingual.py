"""원음 5구간 자막에 영어 원문 줄을 한글 위에 넣는다.
영어 = qa/bite_words.json(최종 음성 받아쓰기, 단어 시각)에서 그 큐 시간에 들린 단어. 넘치면 발화 시각에 맞춰 큐를 나눈다.
python bilingual.py <in.ass> <bites.json> <out.ass>"""
import json, re, sys
from PIL import ImageFont
src, man, dst = sys.argv[1:4]
F = ImageFont.truetype('E:/ytflow-local/runner/ytflow/assets/fonts/NanumGothic-Regular.ttf', 34)
FK = ImageFont.truetype('E:/ytflow-local/runner/ytflow/assets/fonts/NanumGothic-Bold.ttf', 52)
MAXW = 1680
W = json.load(open('qa/bite_words.json', encoding='utf-8'))
# 받아쓰기가 잘못 들은 곳만 콜 웹캐스트 원문(sources/webcast/call_words.json)으로 바로잡는다
# 표기만 고친다(낱말은 들린 그대로): 고유명사·대문자·동음이의 'there'. 단어 하나씩, 시각은 그대로.
# Q04 651.0 'start'·654.26 'on' 은 오인식(웹캐스트 받아쓰기·녹취 원문 "technology, so to see … business model.") — Fable 검수 필수 1
EDIT = {}  # 마이크론: large-v3 받아쓰기 오인식은 src/bites_lv3.json 에서 바로잡음
for (q, i), t in EDIT.items():
    W[q][i][2] = t
for q in W:
    W[q] = [w for w in W[q] if w[2]]
def cs(t): h, m, s = t.split(':'); return int(h)*3600+int(m)*60+float(s)
def ts(x): c = round(x*100); return f"{c//360000}:{c//6000%60:02d}:{c//100%60:02d}.{c%100:02d}"
def eng(q, ws):
    t = ''.join(w[2] for w in ws).strip()
    return t.replace('{', '(').replace('}', ')').replace('\\', '/')
spans = json.load(open(man, encoding='utf-8'))['bites']
lines = open(src, encoding='utf-8-sig').read().splitlines()
out, log = [], []
for l in lines:
    if not l.startswith('Dialogue:'): out.append(l); continue
    r = l.split(',', 9); a, z, ko = cs(r[1]), cs(r[2]), r[9].strip()
    b = next((b for b in spans if min(b['end'], z) - max(b['start'], a) > (z - a) / 2), None)
    if not b: out.append(l); continue
    q = b['id']
    ws = [w for w in W[q] if a <= (w[0]+w[1])/2 < z]
    # 앞 큐가 끝난 뒤 첫 큐 앞·구간 끝에 걸친 단어도 놓치지 않게: 구간 첫·끝 큐는 구간 밖 단어까지
    if a == min(cs(x.split(',',9)[1]) for x in lines if x.startswith('Dialogue:') and b['start']-.01 <= cs(x.split(',',9)[1]) < b['end']):
        ws = [w for w in W[q] if (w[0]+w[1])/2 < z]
    if abs(z - b['end']) < .05:
        ws = [w for w in W[q] if (w[0]+w[1])/2 >= a]
    parts = [(a, z, ws, ko)]
    while any(F.getlength(eng(q, p[2])) > MAXW for p in parts):
        new = []
        for p in parts:
            if F.getlength(eng(q, p[2])) <= MAXW: new.append(p); continue
            pa, pz, pw, pk = p
            k = len(pw) // 2
            # 문장 끝(쉼표·마침표)이 가운데 근처면 거기서
            for d in range(0, len(pw)//3):
                for j in (k+d, k-d):
                    if 0 < j < len(pw) and pw[j-1][2].strip()[-1:] in ',.': k = j; break
                else: continue
                break
            cut = round(pw[k][0], 2)
            sp = [m.start() for m in re.finditer(' ', pk)]
            frac = (cut - pa) / (pz - pa)
            ki = min(sp, key=lambda i: abs(i/len(pk) - frac)) if sp else len(pk)//2
            new += [(pa, cut, pw[:k], pk[:ki].strip()), (cut, pz, pw[k:], pk[ki:].strip())]
            log.append(f'{q} {ts(pa)} 나눔 @{ts(cut)}')
        parts = new
    for pa, pz, pw, pk in parts:
        e = eng(q, pw)
        assert e and F.getlength(e) <= MAXW and FK.getlength(pk) <= 1700, (q, e, pk)
        r[1], r[2] = ts(pa), ts(pz)
        r[9] = '{\\fs34\\c&H00D8D8D8&\\b0}' + e + '\\N{\\r}' + pk
        out.append(','.join(r))
open(dst, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(log))
