"""ASIC 2편 — 원본 발언 구간만 받아(영어 원음) faster-whisper 로 단어 시각 받아쓰기.

실행: python projects/20261204-market-deep-asic-links/02_script/get_sources.py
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
    "gar_dec": ("Q4zmoZfJdEs", 4710, 4850),   # 78:30~80:50 디코드·HBM·SRAM
    "gar_trn4": ("Q4zmoZfJdEs", 1845, 1885),  # 30:45~31:25 트레이니엄4 목표
    "mm_gang": ("KIz7svOhq4s", 1420, 1490),   # 23:40~24:50 연결이 풀려야
}


def fetch(name, vid, a, b):
    """영상 전체를 한 번 받아(_src/full_<id>.mp4, 구간 받기는 ffmpeg 가 멈춤 — 12-03) 그 구간만 잘라 낸다."""
    out = SRC / f"{name}.mp4"
    if out.exists():
        return out
    full = SRC / f"full_{vid}.mp4"
    if not full.exists():
        subprocess.run([sys.executable, "-m", "yt_dlp", "--no-warnings", "--js-runtimes", "node",
                        "-f", "bv*[height<=720][vcodec^=avc1]+ba[ext=m4a]/bv*[height<=720]+ba/b",
                        "--merge-output-format", "mp4", "-o", str(full), f"https://www.youtube.com/watch?v={vid}"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", str(full), "-t", str(b - a),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-b:a", "192k", str(out)], check=True)
    return out


def transcribe(path):
    tr = path.with_suffix(".tr.json")
    if tr.exists():
        return
    import numpy as np
    from faster_whisper import WhisperModel
    # PyAV 버전 차이를 피해 ffmpeg 로 16kHz 모노를 직접 읽음 (ytflow/stages/align.py 와 같은 방식)
    raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(path), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(audio, language="en", word_timestamps=True, vad_filter=True)
    data = [{"text": s.text.strip(), "words": [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for w in (s.words or [])]}
            for s in segs]
    tr.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    for n, (v, a, b) in CLIPS.items():
        p = fetch(n, v, a, b)
        transcribe(p)
        print("ok", n, flush=True)
