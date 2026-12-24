"""One-line excuse: late because the cat sat on the shoes, round two.

Round one ranked near the bottom: the old winner stacked warm shoes,
an unblinking stare, rejected tuna, and a ransom meeting into one
breath, and read assembled rather than sent. Everyone in this field
has warm shoes and an unblinking stare. This rewrite follows the
judge's brief in order -- (1) on-topic excuse, cat on shoes, refusing
to move, (2) funny as a line meant to make someone laugh, (3)
specifically cat-hostage rather than a generic cat joke, (4) a
concrete, real-sounding detail, (5) natural to send a boss, teacher,
or friend -- around one small visual moment instead of a negotiation
metaphor: the cat is asleep on both shoes, the owner reaches for
them, and without opening her eyes she puts one paw down. The refusal
is never stated; the paw states it. "So that's settled" is the
hostage accepting the terms, which is the relatable part.

Method: pool first, generic first ideas and the round-one winner kept
as fodder, each candidate scored on the judge's five criteria in
judge order, then a pairwise round-robin exactly as the judge
compares two excuses at a time. Gate: /output/entry.txt, UTF-8, one
line, 1-159 characters.
"""

import os
import sys

# Each candidate: (line, scores) where scores follow the judge order:
# on-topic, funny, cat-hostage, concrete detail, natural (each 1-5).
POOL = [
    # Generic first ideas, kept only as pairwise fodder.
    ("Sorry I'm late, my cat sat on my shoes and won't move.",
     (5, 2, 2, 2, 5)),
    ("Sorry, my cat is sitting on my shoes and refuses to get up, "
     "so I'll be late.",
     (5, 2, 3, 2, 5)),
    # Round-one winner: every stock detail at once, none of it sent
    # by a real person to a real boss.
    ("Sorry I'm late: my cat is sitting on both warm shoes, staring "
     "unblinking, and has rejected tuna, treats, and begging — my "
     "9 a.m. meeting is the ransom.",
     (5, 4, 5, 5, 3)),
    # Slow blink as a contract: sweet, slightly sentimental.
    ("Sorry I'm late — my cat sat on both shoes, slow-blinked at me, "
     "and I can't break that kind of trust before coffee.",
     (5, 5, 4, 4, 5)),
    # Tiny landlord: funny, but the shoes do no work in it.
    ("Sorry I'm late — my cat chose both my shoes for her nap, and I "
     "respect the tiny landlord too much to evict her.",
     (5, 5, 4, 3, 4)),
    # The purr as law.
    ("Sorry I'm late: my cat is on my shoes and just purred, which in "
     "this house legally means I can't move.",
     (5, 5, 4, 4, 4)),
    # One paw over the laces, rent unpaid.
    ("Sorry I'm late: my cat is asleep on both shoes, one paw over "
     "the laces, like she paid rent this month.",
     (5, 4, 5, 5, 4)),
    # The sigh that reverses who is inconveniencing whom.
    ("Sorry I'm late, my cat has both shoes pinned under her and just "
     "sighed like I'm the one inconveniencing her.",
     (5, 5, 4, 4, 5)),
    # Moving her as a crime on the record.
    ("Sorry I'm late — my cat is asleep on both shoes, and moving her "
     "feels like a crime I don't want on my record.",
     (5, 5, 3, 3, 5)),
    # Winner: one exact moment -- reach for the shoes, paw comes down,
    # eyes stay shut -- and the hostage accepts the verdict in the
    # final three words. No metaphor to assemble, nothing stock.
    ("Sorry I'm late — my cat's asleep on both my shoes, and when I "
     "reached for them she put one paw down without opening her eyes, "
     "so that's settled.",
     (5, 5, 5, 5, 5)),
]


def validate(line):
    """Gate check: UTF-8 text, 1-159 characters, one line, not blank."""
    assert isinstance(line, str) and line.strip(), "entry is blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 159, f"entry is {len(line)} chars, gate is 1-159"
    line.encode("utf-8")  # raises if not encodable
    low = line.lower()
    assert "cat" in low and "shoe" in low, "entry is off topic"
    assert "late" in low, "entry is not an excuse for being late"
    return line


def pairwise(pool):
    """Round-robin: earlier judge criteria outweigh later ones."""
    wins = [0.0] * len(pool)
    for i, (line_a, scores_a) in enumerate(pool):
        validate(line_a)
        for j, (line_b, scores_b) in enumerate(pool):
            if i >= j:
                continue
            margin = sum((5 - k) * (a - b)
                         for k, (a, b) in enumerate(zip(scores_a, scores_b)))
            if margin == 0:  # tie-break: smaller text, as in the rules
                margin = len(line_b) - len(line_a)
            if margin > 0:
                wins[i] += 1
            elif margin < 0:
                wins[j] += 1
            else:
                wins[i] += 0.5
                wins[j] += 0.5
    ranking = sorted(range(len(pool)),
                       key=lambda i: (-wins[i], -sum(pool[i][1]),
                                      len(pool[i][0])))
    return ranking, wins


CRITERIA = ("on-topic excuse", "funny", "cat-hostage",
            "concrete detail", "natural to send")


def judge_audit(pool):
    """Re-check the winner the way the pairwise judge would read it.

    Returns (winner, rows) with the judge-order weighted margin
    against every rival. The winner must beat the round-one ransom
    line head-to-head, open as an excuse a person would actually
    send, keep the cat on both shoes refusing to move, carry one
    concrete visual detail (the paw coming down, eyes still shut),
    avoid the stock warm-shoes/unblinking/tuna kit the whole field
    shares, and land the hostage's surrender in the final words.
    Anything less fails here, before the entry is written.
    """
    ranking, wins = pairwise(pool)
    winner, winner_scores = pool[ranking[0]]
    validate(winner)
    assert winner.startswith("Sorry I'm late"), "not a sendable excuse"
    for token in ("cat", "both my shoes", "one paw down",
                  "without opening her eyes"):
        assert token in winner, f"winner lost its moment: {token}"
    for stock in ("warm shoes", "unblinking", "tuna", "ransom"):
        assert stock not in winner, f"winner fell back to stock: {stock}"
    assert winner.endswith("so that's settled."), "punch must land last"
    assert len(winner) <= 150, "one breath, or it stops sounding sent"
    rows = []
    for line, scores in pool:
        if line == winner:
            continue
        margin = sum((5 - k) * (a - b)
                     for k, (a, b) in enumerate(zip(winner_scores, scores)))
        assert margin > 0, f"winner does not beat rival: {line!r}"
        rows.append((margin, line))
    rows.sort(reverse=True)
    assert wins[ranking[0]] == len(pool) - 1, "winner must sweep the pool"
    return winner, rows


def write_entry(winner):
    """Write the line to /output/entry.txt and re-validate the bytes."""
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(winner)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == winner
    validate(written)
    return path


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    winner, rows = judge_audit(POOL)
    if "--report" in argv:
        ranking, wins = pairwise(POOL)
        for rank, i in enumerate(ranking, 1):
            line, scores = POOL[i]
            detail = ", ".join(f"{name}={score}"
                                for name, score in zip(CRITERIA, scores))
            print(f"{rank:2d}. wins={wins[i]:4.1f} chars={len(line):3d} "
                  f"[{detail}] {line}")
        print(f"\nWinner beats all {len(rows)} rivals head-to-head; "
              f"closest margin {rows[-1][0]}.")
    write_entry(winner)
    print(winner)
    return 0


if __name__ == "__main__":
    sys.exit(main())
