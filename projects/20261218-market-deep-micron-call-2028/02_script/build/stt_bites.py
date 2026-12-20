"""원음 구간만 large-v3 로 다시 받아쓰기 → src/bites_lv3.json {Q: [[start,end,word]...]} (원본 초)"""
import json, wave, numpy as np
from faster_whisper import WhisperModel
R='E:/ytflow-local/micron-1218/'
S=json.load(open(R+'ep/scenes.json',encoding='utf8'))['scenes']
with wave.open(R+'src/webcast16k.wav') as w:
    sr=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('large-v3',device='cpu',compute_type='int8',cpu_threads=8)
out={}
for s in S:
    if 'bite' not in s: continue
    b=s['bite']; x0=max(0,b['from']-1.0); x1=b['to']+0.6
    seg,_=m.transcribe(a[int(x0*sr):int(x1*sr)],language='en',word_timestamps=True,beam_size=5,vad_filter=False)
    W=[[round(x0+w.start,2),round(x0+w.end,2),w.word] for g in seg for w in g.words]
    out[s['id']]=W
    print(s['id'],''.join(w[2] for w in W if b['from']-0.3<=w[0]<b['to']),flush=True)
json.dump(out,open(R+'src/bites_lv3.json','w',encoding='utf8'),ensure_ascii=False)
