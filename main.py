#!/usr/bin/env python3
"""One-line excuse: late because the cat sat on the shoes and refused to move.

Method (from the make.fun one-liner playbook):
- Generate a pool, kill the first generic ideas, then rank pairwise.
- Stack two techniques: hostage negotiation (rejected offers) + stakes
  (the 9 a.m. meeting), on top of concrete relatable detail (both warm
  shoes, unblinking stare).
- Punch word last: "ransom".
- Judge criteria, in order: on-topic excuse, funny, specifically
  cat-hostage, concrete detail, natural to send a boss/teacher/friend.
Gate: /output/entry.txt must be UTF-8, 1-159 characters, one line.
"""

import os
import re
import sys

# Pool: generic first ideas first (they should lose), then stacked variants.
POOL = [
    "Sorry I'm late, my cat sat on my shoes and won't move.",
    "Sorry, my cat is sitting on my shoes and refuses to get up, so I'll be late.",
    "I'm late because my cat has claimed my shoes and I can't move her.",
    "Sorry I'm late: my cat is on my shoes, staring at me like I owe her rent.",
    "Sorry I'm late — my cat claimed both warm shoes and won't blink, let alone move.",
    "Sorry I'm late: my cat's warming both shoes and rejected tuna, treats, and begging.",
    "Sorry I'm late — my cat is sitting on both warm shoes, unblinking, and rejected tuna, treats, and begging; my 9 a.m. meeting is the ransom.",
    "Sorry I'm late: my cat is sitting on both warm shoes, staring unblinking, and has rejected tuna, treats, and begging — my 9 a.m. meeting is the ransom.",
    "Sorry I'm late — my cat's on both warm shoes, unblinking, and negotiations have escalated to HR.",
    "Sorry I'm late: my cat claimed both warm shoes, unblinking, and rejected tuna and treats — apparently I'm the one being house-trained.",
    "Sorry I'm late, my cat is sitting on my warm shoes and wants the apology I promised her last night, in writing.",
    "Sorry I'm late — both shoes are warm, occupied, and guarded by an unblinking cat who has rejected every bribe.",
]

# Concrete, real-sounding details the brief rewards.
DETAILS = ["warm shoes", "warming both shoes", "unblinking", "9 a.m. meeting",
           "promised her last night", "both shoes", "both warm shoes"]
# Hostage-negotiation vocabulary: offers made and refused.
NEGOTIATION = ["rejected", "ransom", "negotiations", "bribe", "begging",
               "hostage", "claimed", "guarded", "escalated"]
# Stakes: something real is being lost or an authority is involved.
STAKES = ["meeting", "hr", "rent", "in writing", "house-trained"]
# Strong punch words when they land last.
PUNCH_LAST = ["ransom.", "hr.", "house-trained.", "writing.", "bribe.", "rent."]


def score(line: str) -> dict:
    """Rubric mirroring the judge's criteria, each dimension 0-5."""
    low = line.lower()
    words = re.findall(r"[a-z0-9']+", low)

    # 1. On topic: an excuse for lateness, cat, shoes, refusal to move.
    on_topic = 0
    on_topic += 1 if ("sorry" in low or "late" in low) else 0
    on_topic += 1 if "cat" in low else 0
    on_topic += 1 if "shoe" in low else 0
    on_topic += 1 if any(w in low for w in
                          ["won't", "refus", "rejected", "claimed", "occupied",
                           "can't move", "let alone move"]) else 0
    on_topic += 1 if ("late" in low and "cat" in low and "shoe" in low) else 0

    # 2. Funny: stacked techniques (negotiation + stakes + rule of three).
    funny = 0
    funny += 2 if any(w in low for w in NEGOTIATION) else 0
    funny += 1 if any(w in low for w in STAKES) else 0
    funny += 1 if low.count(",") >= 2 and " and " in low else 0  # rule of three
    funny += 1 if low.rstrip().endswith(tuple(PUNCH_LAST)) else 0

    # 3. Specifically cat-hostage, not a generic cat joke.
    hostage = min(5, sum(1 for w in NEGOTIATION if w in low)
                  + (1 if "both" in low else 0))

    # 4. Concrete detail: warm shoes, unblinking stare, meeting, promise.
    detail = min(5, sum(1 for d in DETAILS if d in low) + 1)

    # 5. Natural one-line excuse to a boss/teacher/friend + delivery.
    natural = 5
    if not low.startswith("sorry"):
        natural -= 1
    if len(line) > 159:
        natural -= 3
    if len(words) > 28:
        natural -= 1
    if low.replace("a.m.", "").replace("p.m.", "").count(".") > 1:
        natural -= 1  # more than one real sentence
    natural = max(0, natural)

    parts = {
        "on_topic": on_topic,
        "funny": funny,
        "cat_hostage": hostage,
        "concrete_detail": detail,
        "natural_excuse": natural,
    }
    parts["total"] = sum(parts.values())
    return parts


def pairwise(pool):
    """Round-robin head-to-head, like the judge: higher rubric total wins,
    ties go to the shorter line (the house tie-break favours smaller text)."""
    wins = {line: 0 for line in pool}
    for i, a in enumerate(pool):
        for b in pool[i + 1:]:
            sa, sb = score(a)["total"], score(b)["total"]
            if sa > sb or (sa == sb and len(a) < len(b)):
                wins[a] += 1
            elif sb > sa or (sa == sb and len(b) < len(a)):
                wins[b] += 1
    return wins


def validate(line: str) -> None:
    """Gate check: UTF-8 text, 1-159 characters, one line, not blank."""
    assert isinstance(line, str) and line.strip(), "entry is blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 159, f"entry is {len(line)} chars, gate is 1-159"
    line.encode("utf-8")  # raises if not encodable
    low = line.lower()
    assert "cat" in low and "shoe" in low, "entry is off topic"


def main() -> int:
    wins = pairwise(POOL)
    ranked = sorted(POOL, key=lambda l: (-wins[l], -score(l)["total"], len(l)))
    best = ranked[0]
    validate(best)

    if "--report" in sys.argv:
        for line in ranked:
            s = score(line)
            print(f"wins={wins[line]:2d} total={s['total']:2d} "
                  f"chars={len(line):3d} {s} {line}")
        print(f"\nBEST ({len(best)} chars): {best}")

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(best)
    # Read back and re-validate exactly what the gate will see.
    with open(path, encoding="utf-8") as fh:
        validate(fh.read())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
