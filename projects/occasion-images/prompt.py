"""Print the full image-model prompt for one shot, or all of them.

    python prompt.py 0101-new-years-day
    python prompt.py --all          # one JSON object per line: slug, prompt
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "shots.json").read_text(encoding="utf-8"))


def build(shot: dict) -> str:
    style = DATA["style_red"] if shot["accent_color"] == "red" else DATA["style"]
    tone = DATA["tones"][shot["tone"]]
    accent = "red" if shot["accent_color"] == "red" else "gold"
    return (
        f"{style} {tone} Scene: {shot['prompt_scene']} "
        f"The only {accent} element is {shot['accent']}."
    )


def main(argv: list[str]) -> int:
    shots = {s["slug"]: s for s in DATA["shots"]}
    if not argv:
        print(__doc__)
        return 1
    if argv[0] == "--all":
        for s in DATA["shots"]:
            print(json.dumps({"slug": s["slug"], "prompt": build(s)}, ensure_ascii=False))
        return 0
    shot = shots.get(argv[0])
    if shot is None:
        print(f"unknown slug: {argv[0]}", file=sys.stderr)
        return 1
    print(build(shot))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
