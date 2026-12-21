"""Check bounded-read hints and arithmetic fixtures, not model output quality."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
entry = (root / "SKILL.md").read_text(encoding="utf-8")
if len(entry.encode()) > 4200 or "](references/iteration-guide.md)" not in entry:
    raise ValueError("Check entry budget and guide routing")
entry = (root / "references/iteration-guide.md").read_text(encoding="utf-8")
checked = set()
for row in entry.splitlines():
    path = None
    for link, section, start, end in re.findall(
        r"\]\(([^)]+)\)|§(\d+) [^()]*\((\d+)–(\d+)\)", row
    ):
        if link:
            path = "references/" + link
            continue
        lines = (root / path).read_text(encoding="utf-8").splitlines()
        a, b = int(start) - 1, int(end)
        if not (0 <= a < b <= len(lines) and lines[a].startswith(f"## {section}. ")):
            raise ValueError((path, section, start))
        if any(x.startswith("## ") for x in lines[a+1:b]) or (
            b < len(lines) and not lines[b].startswith("## ")
        ):
            raise ValueError((path, section, end))
        checked.add((path.split("/")[1][:2], section))
if checked != {("43","3"), ("43","4"), ("47","2"), ("46","2"), ("46","4"), ("46","6")}:
    raise ValueError(checked)


def grow(manual, water=20):
    registered = manual and water < 100
    water = min(100, water + 50)
    growth = 40
    states = []
    for _ in range(3):
        growth = min(100, growth + (20 if water >= 40 else 0))
        water = max(0, water - 10)
        states.append((water, growth))
    return registered, states


for manual in (True, False):
    if grow(manual) != (manual, [(60, 60), (50, 80), (40, 100)]):
        raise ValueError("growth trace")
if grow(True, 100)[0] or grow(False)[0]:
    raise ValueError("registration near miss")


# First draft: three immediate parries before recovery, then a missed execution.
posture = 0
trace = []
for _ in range(3):
    posture = min(90, posture + 30)
    trace.append(posture)
if trace != [30, 60, 90] or trace[-1] // 2 != 45:
    raise ValueError("parry trace")
