import sys, json
from faster_whisper import WhisperModel
src, out, model = sys.argv[1], sys.argv[2], sys.argv[3]
m = WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=12)
import wave, numpy as np
w=wave.open(src); audio=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
segs, info = m.transcribe(audio, language="en", word_timestamps=True, vad_filter=True, beam_size=5)
res = []
with open(out + ".txt", "w", encoding="utf-8") as f:
    for s in segs:
        res.append({"start": s.start, "end": s.end, "text": s.text, "words": [[w.start, w.end, w.word] for w in s.words]})
        f.write(f"[{s.start:8.2f}] {s.text.strip()}\n"); f.flush()
json.dump(res, open(out + ".json", "w", encoding="utf-8"), ensure_ascii=False)
print("done", len(res))
