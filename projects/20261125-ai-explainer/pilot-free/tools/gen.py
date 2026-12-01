"""시범 그림 생성 — Codex 구독 $imagegen, 기준 그림(-i)으로 같은 인물 유지. 사용: python gen.py batch1|batch2"""
import subprocess, sys, json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

D = Path(__file__).parent / "img"
STYLE = ("Style: risograph print illustration, two-ink look (deep ink navy #13223a and mint cyan #3fe0c5) with a little mustard yellow, "
         "on warm off-white paper, visible grain and halftone dots, slightly misregistered print, bold simple shapes, editorial magazine feel, "
         "cinematic wide composition with depth and dramatic light. Absolutely no text, letters, numbers or labels anywhere.")
CAST = ("Characters (keep them exactly as in the attached reference sheet): 'the AI' = small round figure folded from white paper like origami "
        "with a single horizontal glowing mint-cyan visor slit; 'the researcher' = faceless figure in a mustard-yellow sweater, short dark hair.")
LOOP = ("'The loop' = a big circular track seen from a high three-quarter angle, with exactly four round platforms evenly spaced on it: "
        "TOP platform has a giant magnifying glass over a scattered pile of question cards (choosing the problem); "
        "RIGHT platform has a desk with a glowing code screen (writing code); BOTTOM platform has lab flasks and a chart board (running experiments); "
        "LEFT platform has a folding table where a new paper figure is being folded (building the next model). Curved arrows run clockwise between platforms.")

JOBS = {
 "batch1": {
  "desk_code": "the AI sits at a desk typing; behind it a towering, toppling stack of printed code pages fills the frame, tiny researchers look up at the stack from the floor. dark navy night room lit by the cyan visor glow.",
  "fold_next": "close-up: the AI carefully folds a fresh sheet of paper into a slightly larger, newer AI figure lying on a work table, its visor light shining on the new figure. quiet, mysterious, dark background.",
  "chain": "a long line of AI paper figures receding to the horizon, each one folding the next, slightly larger one; endless chain under a dark sky, cyan glow points along the line.",
  "tile": "top-down view of a huge dark floor made of square tiles; on almost every tile stands an AI figure; one single tile in the middle is lit warm mustard, and the researcher stands alone on it holding a pencil.",
  "spiral": "the loop seen as a glowing spiral track that tightens toward the center, a small paper figure running along it, motion streaks getting faster toward the center. " ,
  "lab": "a lab: several AI figures work with flasks and a big chart board, one of them pushes a tall cyan progress bar almost all the way to the top of a frame; busy, energetic.",
  "footnote": "a giant sheet of paper filling the frame, a large magnifying glass held by the researcher hovers over a tiny asterisk footnote mark at the very bottom corner of the sheet; spotlight on the footnote.",
  "reach": "the researcher holds a pencil; an AI figure behind them slowly reaches a paper hand toward the pencil; tense, cinematic, dark background with a cyan rim light.",
  "loop_empty": LOOP + " All four platforms are empty, no figures. Dark navy background, the loop glows faintly.",
 },
 "batch2": {
  "loop_humans": "Keep the loop exactly as in the attached loop image (same angle, same four platforms and props). Now a researcher stands working on every one of the four platforms.",
  "loop_ai": "Keep the loop exactly as in the attached loop image. Now an AI figure works on every one of the four platforms, including the top one; cyan glow everywhere.",
  "loop_question": "Keep the loop exactly as in the attached loop image. On each of the four platforms stands a dark featureless silhouette lit from behind, identity hidden.",
  "loop_code_ai": "Keep the loop exactly as in the attached loop image. Only the RIGHT platform (code desk) is lit: an AI figure types there; the other three platforms are dim and empty.",
  "loop_mixed": "Keep the loop exactly as in the attached loop image. AI figures work on the RIGHT, BOTTOM and LEFT platforms (cyan glow); on the TOP platform (question cards and magnifying glass) the researcher stands alone in warm mustard light, choosing a card.",
 },
}


def run(name, prompt, refs):
    out = D / f"{name}.png"
    if out.exists():
        return name, "skip"
    task = (f"Use the $imagegen skill to generate ONE landscape 16:9 image and save it exactly as ./{name}.png in the current folder. "
            f"Do not create or edit any other file. Image: {prompt} {CAST} {STYLE}")
    import shutil
    args = [shutil.which("codex"), "exec"]
    for r in refs:
        args += ["-i", str(D / r)]
    args += ["--skip-git-repo-check", "-s", "workspace-write", "-C", str(D), "-"]
    p = subprocess.run(args, input=task, text=True, capture_output=True, encoding="utf-8", timeout=1200, shell=False)
    return name, "ok" if out.exists() else ("FAIL " + p.stdout[-300:] + p.stderr[-300:])


if __name__ == "__main__":
    b = sys.argv[1]
    refs = ["ref_cast.png"] + (["loop_empty.png"] if b == "batch2" else [])
    import shutil
    exe = shutil.which("codex")
    with ThreadPoolExecutor(4) as ex:
        futs = [ex.submit(run, n, p, refs) for n, p in JOBS[b].items()]
        for f in futs:
            print(*f.result(), flush=True)
