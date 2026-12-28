#!/usr/bin/env python3
"""Offline checks for the stored game data. Run: python3 tests/check.py

1. Every question in cases.json is answered by one row of its reference file.
2. Gear items follow the rules at the top of gear.md.
3. Skill orders respect maximum levels, prerequisites and the SP available.
4. Every reference file has a check date and sources, and every skill's links to files work.

It does not go online and does not run Claude. The "behaviour" cases are for
trying by hand.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / ".claude" / "skills"
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


def rows(path):
    """Table rows of a file, as lists of cells."""
    return [[c.strip() for c in line.strip().strip("|").split("|")]
            for line in path.read_text().splitlines() if line.startswith("|")]


# 1. Questions
data = json.loads((ROOT / "tests" / "cases.json").read_text())
row_chars = 0
for case in data["facts"]:
    path = SKILLS / case["skill"] / "references" / case["file"]
    hits = [l for l in path.read_text().splitlines() if case["row"].lower() in l.lower()]
    good = [l for l in hits if all(e in l for e in case["expect"])]
    check(good, f"case {case['id']}: no row with {case['row']!r} has {case['expect']}")
    check(case["sources"], f"case {case['id']}: no source")
    row_chars += sum(map(len, hits))

# 2. Gear rules: type -> stat -> function of level
RULES = {
    "Bow": {"STR": lambda l: l, "DEX": lambda l: 2 * l + 5},
    "Crossbow": {"STR": lambda l: l - 10 if l >= 20 else 0, "DEX": lambda l: 2 * l + 5},
    "Wand": {"LUK": lambda l: l - 5 if l >= 60 else l - 10, "INT": lambda l: 2 * l},
    "Staff": {"LUK": lambda l: l - 5, "INT": lambda l: 2 * l},
    "Claw": {"DEX": lambda l: l},
    "DEX dagger": {"DEX": lambda l: l - 5, "LUK": lambda l: 2 * l},
    "STR dagger": {"STR": lambda l: l - 5, "LUK": lambda l: 2 * l},
    **{t: {"DEX": lambda l: l, "STR": lambda l: 2 * l + 5}
       for t in ("Two-handed sword", "Two-handed axe", "Polearm")},
}
gear = 0
for r in rows(SKILLS / "maplestory-stats/references/gear.md"):
    if len(r) == 4 and r[1] in RULES:
        gear += 1
        for n, stat in re.findall(r"(\d+) (STR|DEX|INT|LUK)", r[3]):
            want = RULES[r[1]][stat](int(r[2]))
            check(int(n) == want, f"gear: {r[0]} needs {n} {stat}, rule says {want}")
check(gear > 30, "gear: item table not found")

# 3. Skill orders
table = rows(SKILLS / "maplestory-skill-points/references/skills.md")
skills = [r for r in table if len(r) == 4 and r[2].isdigit()]
orders = [r for r in table if len(r) == 4 and re.fullmatch(r"\d+-\d+", r[1])]
ALIAS = {"F/P Wizard": "F/P", "I/L Wizard": "I/L", "Thief (Assassin)": "Thief"}
check(len(orders) == 14, f"skills: expected 14 orders, found {len(orders)}")


def lookup(job, name):
    for jobs, skill, top, needs in skills:
        if ALIAS.get(job, job) in jobs.split(", ") and (
                skill == name or (name.endswith("Mastery") and "Mastery" in skill)):
            return skill, int(top), needs
    return None


for job, levels, order, _ in orders:
    first, last = map(int, levels.split("-"))
    budget = 1 + 3 * (last - first)
    now = {}
    for name, level in re.findall(r"([A-Z][A-Za-z':/ ]*?) (\d+)(?=[,.]| and |$)", order.split("Final:")[0]):
        name = re.sub(r"^.* on ", "", name)
        found = lookup(job, name)
        if not found:
            errors.append(f"skills: {job} order uses unknown skill {name!r}")
            continue
        skill, top, needs = found
        level = int(level)
        check(level <= top, f"skills: {job} {name} {level} is over the maximum {top}")
        need = re.fullmatch(r"(.+) (\d+)", needs)
        if need and level:
            have = max([v for k, v in now.items()
                        if k == need[1] or ("Mastery" in need[1] and "Mastery" in k)] or [0])
            check(have >= int(need[2]), f"skills: {job} takes {name} before {needs}")
        now[skill] = max(level, now.get(skill, 0))
    check(sum(now.values()) <= budget, f"skills: {job} order uses {sum(now.values())} SP of {budget}")

# 4. Files
for path in SKILLS.glob("*/references/*.md"):
    text = path.read_text()
    check(re.search(r"20\d\d-\d\d-\d\d", text), f"{path.name}: no check date")
    check("https://" in text, f"{path.name}: no sources")
for path in SKILLS.glob("*/SKILL.md"):
    text = path.read_text()
    check(f"name: {path.parent.name}\n" in text, f"{path}: name differs from its folder")
    for ref in set(re.findall(r"references/[\w-]+\.md", text)):
        check((path.parent / ref).exists(), f"{path.parent.name}: missing {ref}")

for e in errors:
    print("FAIL", e)
n = len(data["facts"])
print(f"{n} questions, {gear} gear items, {len(orders)} skill orders: "
      f"{'OK' if not errors else str(len(errors)) + ' problems'}. "
      f"Average stored text matched per question: {row_chars // n} characters.")
sys.exit(bool(errors))
