"""ASIC 1편 — 원본 발언 구간만 받아(영어 원음) faster-whisper 로 단어 시각 받아쓰기.

실행: python projects/20261203-market-deep-asic-makers/02_script/get_sources.py
결과: 04_assets/footage/_src/<name>.mp4 (구간 파일, 시작 = off 초) + <name>.tr.json [{"words":[{"w","s","e"}]}]
"""
import json
import subprocess
import sys
from pathlib import Path

P = Path(__file__).resolve().parents[1]
SRC = P / "04_assets/footage/_src"
SRC.mkdir(parents=True, exist_ok=True)

# name: (영상 id, 시작 초, 끝 초)
CLIPS = {
    "tan_cot": ("CaK1eNKF9nY", 90, 210),
    "tan_div": ("CaK1eNKF9nY", 1030, 1110),
    "mm_next": ("KIz7svOhq4s", 195, 250),
    "mm_know": ("KIz7svOhq4s", 915, 975),
    "mm_attach": ("KIz7svOhq4s", 1015, 1140),
    "mm_zero": ("KIz7svOhq4s", 1188, 1245),
    "gar_trn": ("Q4zmoZfJdEs", 1715, 1895),
    "mm_books": ("8Lz9unzEW4g", 25, 100),
}


def fetch(name, vid, a, b):
    out = SRC / f"{name}.mp4"
    if out.exists():
        return out
    subprocess.run([sys.executable, "-m", "yt_dlp", "-f", "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]",
                    "--download-sections", f"*{a}-{b}", "--force-keyframes-at-cuts", "--merge-output-format", "mp4",
                    "-o", str(out), f"https://www.youtube.com/watch?v={vid}"], check=True)
    return out


def transcribe(path):
    tr = path.with_suffix(".tr.json")
    if tr.exists():
        return
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(str(path), language="en", word_timestamps=True, vad_filter=True)
    data = [{"text": s.text.strip(), "words": [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for w in (s.words or [])]}
            for s in segs]
    tr.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    for n, (v, a, b) in CLIPS.items():
        p = fetch(n, v, a, b)
        transcribe(p)
        print("ok", n, flush=True)
