"""시장 편(AI 해자) 구간 그림 — A(리소그래프 세계관) + B(사진·판화). python gen_m.py a1|a2|b"""
import sys, subprocess, shutil
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import gen  # STYLE, CAST

H = Path(__file__).parent
DA, DB = H / "img_m", H / "imgb_m"
DA.mkdir(exist_ok=True); DB.mkdir(exist_ok=True)
CASTLE = ("'The software castle' = a small white stone castle on a hill with exactly three concentric rings around it: "
          "OUTER ring = a circle of mustard office chairs (seats), MIDDLE ring = a circle of navy filing cabinets and a vault door (data), "
          "INNER ring = a circle of glowing mint computer screens (daily work habits). High three-quarter view.")
A1 = {
 "a_castle3": CASTLE + " Calm, the castle stands strong. Small researchers walk between the rings.",
 "a_customers": "at the gate of a white castle, a long queue of small office workers happily signing very long contract scrolls that unroll down the hill; nobody leaves.",
 "a_moat": "a white castle surrounded by a wide water moat; on the far bank several AI figures look across, unable to cross; drawbridge raised.",
 "a_seats": "a huge office floor seen from above where rows of mustard office chairs keep multiplying toward the horizon, each chair with a tiny coin above it.",
 "a_data": "inside a tall vault, endless shelves fill up with folders and records; the researcher pushes another cart of files in.",
 "a_screens": "many researchers sit in identical rows facing glowing mint screens; worn footprints and grooves in the floor show the same daily paths.",
 "a_move": "researchers struggle to carry heavy boxes of files across a narrow rope bridge from one castle to another, sweating, papers flying.",
 "a_split": "a road splits in two: on the left path several small castles sink into the ground, on the right path other castles rise up on pillars glowing mint.",
 "a_chain": "a big plain storage box (warehouse crate) with a thick rulebook sitting on top of it, on a table; a researcher points at the rulebook. Simple, iconic.",
 "a_rulemove": "an AI figure lifts the thick rulebook off the storage box and walks away with it, leaving the plain box alone on the table.",
 "a_empty": "an office at night where screens glow on empty desks; AI figures do the work at the keyboards; no humans anywhere.",
}
A2 = {  # 성 기준 그림을 참조로
 "a_castle_crack": "Keep the castle exactly as in the attached castle image. Now the OUTER chair ring and the INNER screen ring are cracked and crumbling, chairs tipped over and screens dark; the MIDDLE vault ring is intact and glowing.",
 "a_vault_swap": "Keep the castle exactly as in the attached castle image, outer and inner rings already broken. AI figures roll the old vault out of the MIDDLE ring on a cart and wheel a new mint-glowing vault in.",
}
PHOTO = ("Style: cinematic editorial photograph, shot on a full-frame camera, 35mm lens, shallow depth of field, moody natural light, "
         "muted teal-and-amber grade, realistic, high detail, generous empty space on the LEFT third for a headline. No text, no logos, no readable screens, no faces in focus.")
ENGR = ("Style: antique steel engraving / etching illustration, fine black cross-hatching line work, single subject centered-right, "
        "printed on warm cream paper, a single small accent of deep red, lots of empty paper on the LEFT half. No text, no letters, no numbers.")
B = {
 "p_contract": "close-up of two business hands over a long contract on a glass meeting table, a fountain pen signing, city view blurred behind. " + PHOTO,
 "e_castle": "a medieval castle on a hill surrounded by a wide water moat, drawbridge raised. " + ENGR,
 "p_office_rows": "a vast open-plan office with long identical rows of empty desks and chairs stretching into the distance, morning light. " + PHOTO,
 "p_screen_worker": "over-the-shoulder view of an office worker at a desk in front of a monitor showing a blurred business dashboard, late afternoon, tired posture. " + PHOTO,
 "p_boxes": "office movers carrying stacks of cardboard archive boxes full of paper files down a corridor, motion blur. " + PHOTO,
 "e_fork": "an old wooden signpost at a fork in a road, one road going down into shadow, the other going up a sunny hill. " + ENGR,
 "p_empty_office": "an office at night, every monitor on and glowing on empty desks, chairs pushed in, nobody there, eerie quiet. " + PHOTO,
 "p_server_swap": "data center technicians wheeling an old server rack out on a cart while a new rack waits, cold blue aisle light. " + PHOTO,
}


def run(d, name, prompt, refs, cast):
    out = d / f"{name}.png"
    if out.exists():
        return name, "skip"
    body = f"{prompt} {gen.CAST} {gen.STYLE}" if cast else prompt
    task = (f"Use the $imagegen skill to generate ONE landscape 16:9 image and save it exactly as ./{name}.png in the current folder. "
            f"Do not create or edit any other file. Image: {body}")
    args = [shutil.which("codex"), "exec"]
    for r in refs:
        args += ["-i", str(r)]
    args += ["--skip-git-repo-check", "-s", "workspace-write", "-C", str(d), "-"]
    p = subprocess.run(args, input=task, text=True, capture_output=True, encoding="utf-8", timeout=1200)
    return name, "ok" if out.exists() else "FAIL " + (p.stdout + p.stderr)[-300:]


if __name__ == "__main__":
    which = sys.argv[1]
    cast_ref = H / "img" / "ref_cast.png"
    if which == "a1":
        jobs = [(DA, n, p, [cast_ref], True) for n, p in A1.items()]
    elif which == "a2":
        jobs = [(DA, n, p, [cast_ref, DA / "a_castle3.png"], True) for n, p in A2.items()]
    else:
        jobs = [(DB, n, p, [], False) for n, p in B.items()]
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(lambda j: run(*j), jobs):
            print(*r, flush=True)
