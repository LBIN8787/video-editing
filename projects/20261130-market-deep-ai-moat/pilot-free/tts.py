"""박자마다 edge-tts (무료) + 단어별 시각. python tts.py <beats.json>"""
import asyncio, json, sys, subprocess
from pathlib import Path
import edge_tts

OUT = Path(__file__).parent / (sys.argv[2] if len(sys.argv) > 2 else "voice"); OUT.mkdir(exist_ok=True)
VOICE = "ko-KR-InJoonNeural"


async def one(b):
    mp3 = OUT / f"{b['id']}.mp3"
    words = []
    c = edge_tts.Communicate(b["text"], VOICE, rate="+6%", boundary="WordBoundary")
    with open(mp3, "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"w": ch["text"], "t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7})
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp3)],
                               capture_output=True, text=True).stdout)
    return b["id"], {"dur": dur, "words": words}


async def main():
    beats = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["beats"]
    res = dict(await asyncio.gather(*[one(b) for b in beats]))
    (OUT / "timing.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(sum(v["dur"] for v in res.values()), "초", len(res))

asyncio.run(main())
