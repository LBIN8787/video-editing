# 실적 콜 원음 전체 받아쓰기 (발언 구간을 더 찾으려고) → 04_assets/footage/_src/full_<id>.json / .txt (커밋하지 않음)
import json, os, pathlib, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects/20261202-market-deep-optics-after-earnings/04_assets/footage/_src"
RAW = pathlib.Path(os.environ["YTFLOW_DRIVE"]) / "cache/clips/20261202-market-deep-optics-after-earnings/raw"
m = WhisperModel("small.en", device="cpu", compute_type="int8")
for vid in sys.argv[1:]:
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(RAW / f"{vid}.m4a"), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    segs, _ = m.transcribe(np.frombuffer(pcm, np.float32), language="en", word_timestamps=False, beam_size=1, vad_filter=True)
    out = [{"s": round(s.start, 2), "e": round(s.end, 2), "t": s.text.strip()} for s in segs]
    (SRC / f"full_{vid}.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    (SRC / f"full_{vid}.txt").write_text("\n".join(f"{o['s']:8.1f} {o['t']}" for o in out), encoding="utf-8")
    print("ok", vid, len(out))
