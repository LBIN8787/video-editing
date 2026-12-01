"""B안(월텍남식 구조) 그림 — 실사풍 사진 + 판화 삽화 + 바탕 질감. python gen_b.py"""
import subprocess, shutil
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
D = Path(__file__).parent / "imgb"; D.mkdir(exist_ok=True)
PHOTO = ("Style: cinematic editorial photograph, shot on a full-frame camera, 35mm lens, shallow depth of field, moody natural light, "
         "muted teal-and-amber grade, realistic, high detail, generous empty space on the LEFT third for a headline. No text, no logos, no readable screens, no faces in focus.")
ENGR = ("Style: antique steel engraving / etching illustration, fine black cross-hatching line work, single subject centered-right, "
        "printed on warm cream paper, a single small accent of deep red, lots of empty paper on the LEFT half. No text, no letters, no numbers.")
JOBS = {
 "p_office": "a dark open-plan tech office at night, rows of empty desks, every monitor glowing with dense lines of code, one desk lamp on. " + PHOTO,
 "p_server": "a long empty server room aisle, blinking status lights receding into darkness, a single robotic arm at the end assembling a circuit board. " + PHOTO,
 "p_reach": "close-up: a human hand holding a yellow pencil over a paper notebook on a desk; from the right side a sleek white robotic hand slowly reaches toward the pencil. " + PHOTO,
 "p_spiral": "looking straight down a dramatic spiral staircase, the spiral tightening toward the center, slight motion blur on the outer rings. " + PHOTO,
 "p_lab": "a modern research lab at night with no people, glowing screens showing abstract charts, glassware on benches, cool blue light. " + PHOTO,
 "p_hand": "a human hand with a pencil choosing one card from many blank index cards spread on a wooden desk, warm lamp light. " + PHOTO,
 "e_hands": "a mechanical clockwork hand carefully assembling a smaller mechanical hand on a workbench, gears visible. " + ENGR,
 "e_chess": "a chessboard seen from above at an angle: dozens of identical mechanical automaton pieces fill the board, and one single small human king piece stands alone on one square, the square tinted deep red. " + ENGR,
 "e_footnote": "a large magnifying glass resting over the bottom corner of a long old document, enlarging a tiny asterisk mark. " + ENGR,
 "t_paper": "a flat seamless texture of warm cream laid paper with subtle fibers and soft uneven tone, evenly lit, nothing else. No text.",
 "t_wood": "a flat seamless texture of dark walnut wooden tabletop seen straight from above, soft vignette, evenly lit, nothing else. No text.",
}
def run(name, prompt):
    out = D / f"{name}.png"
    if out.exists(): return name, "skip"
    task = (f"Use the $imagegen skill to generate ONE landscape 16:9 image and save it exactly as ./{name}.png in the current folder. "
            f"Do not create or edit any other file. Image: {prompt}")
    p = subprocess.run([shutil.which("codex"), "exec", "--skip-git-repo-check", "-s", "workspace-write", "-C", str(D), "-"],
                       input=task, text=True, capture_output=True, encoding="utf-8", timeout=1200)
    return name, "ok" if out.exists() else "FAIL " + (p.stdout + p.stderr)[-300:]
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(lambda kv: run(*kv), JOBS.items()):
        print(*r, flush=True)
