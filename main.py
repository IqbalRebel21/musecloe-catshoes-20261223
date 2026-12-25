"""One-line excuse: late because the cat sat on the shoes, final round.

What the rounds taught: round one stacked the stock kit (warm shoes,
unblinking stare, rejected tuna, ransom meeting) and sank. Round two
replaced the stack with one small visual moment -- reach for the
shoes, one paw comes down, eyes stay shut, hostage accepts -- and
climbed hard. So the direction is proven; what round two still lacks
is a laugh. "So that's settled" is charming, not funny, and nothing
in the line shows how ready the sender otherwise was.

This final keeps the proven moment and sharpens both ends. The
opening adds the readiness contrast every cat owner recognises --
keys already in hand, socks already on, stopped only at the feet --
in short text-message fragments instead of a written sentence. The
close turns the paw into a verdict: "that was the ruling" lands the
same surrender as "settled" but deadpan, as if a court had spoken
and appeal were not an option. No stock detail returns, no metaphor
stacks up: one moment, one ruling.

Method: pool first, the round-one and round-two lines kept as fodder
alongside eight same-direction rivals (snooze button, gavel, working
from home, rent, royalty), each scored on the judge's five criteria
in judge order -- on-topic excuse, funny, specifically cat-hostage,
concrete detail, natural to send -- then a pairwise round-robin
exactly as the judge compares two excuses at a time. The winner must
beat the round-two line head-to-head on funny and concrete detail
while tying it on topic and hostage feeling, or the audit fails
before anything is written. Gate: entry.txt, UTF-8, 1-159 chars.
"""

import os
import sys

# Each candidate: (line, scores) where scores follow the judge order:
# on-topic, funny, cat-hostage, concrete detail, natural (each 1-5).
POOL = [
    # Generic first idea, kept only as pairwise fodder.
    ("Sorry I'm late, my cat sat on my shoes and won't move.",
     (5, 2, 2, 2, 5)),
    # Round one: every stock detail at once, read assembled, sank.
    ("Sorry I'm late: my cat is sitting on both warm shoes, staring "
     "unblinking, and has rejected tuna, treats, and begging — my "
     "9 a.m. meeting is the ransom.",
     (5, 4, 5, 5, 3)),
    # Round two: the proven moment, but the close only charms.
    ("Sorry I'm late — my cat's asleep on both my shoes, and when I "
     "reached for them she put one paw down without opening her eyes, "
     "so that's settled.",
     (5, 4, 5, 5, 5)),
    # Same moment, paw as snooze button: funny, but the simile
    # explains itself and the sender's readiness never shows.
    ("Sorry I'm late — my cat's asleep on both my shoes and just put "
     "one paw down, eyes shut, like she was hitting snooze on my "
     "whole morning.",
     (5, 5, 5, 4, 4)),
    # Paw as gavel: sharp image, slightly written, no readiness.
    ("Sorry I'm late — my cat's asleep on both my shoes; I reached, "
     "one paw came down, eyes stayed shut, like a judge's gavel.",
     (5, 5, 5, 4, 4)),
    # Consequence ending: relatable, but the work-from-home turn is
    # the field's most obvious exit and the moment gets diluted.
    ("Sorry I'm late — my cat's asleep on both my shoes, and when I "
     "reached for them she put one paw down without opening her "
     "eyes, so I guess I'm joining from home.",
     (5, 5, 4, 4, 5)),
    # Readiness contrast but round two's soft close kept: proves the
    # opening alone is not the upgrade, the verdict is.
    ("Sorry I'm late — keys in hand, socks on, my cat's asleep on "
     "both shoes; I reached for them, one paw came down, eyes "
     "stayed shut, so that's settled.",
     (5, 4, 5, 5, 5)),
    # Rent punch: a stock cat joke wearing the moment as a costume.
    ("Sorry I'm late — my cat's asleep on both shoes; I reached, "
     "one paw came down, eyes shut, overruled by someone who pays "
     "no rent.",
     (5, 5, 4, 5, 4)),
    # Royalty ending: generic cat worship, shoes stop mattering.
    ("Sorry I'm late — my cat's asleep on both my shoes, one paw "
     "down, eyes shut, so I'll be there when Her Majesty releases "
     "my feet.",
     (5, 4, 4, 4, 4)),
    # Final-answer ending: deadpan, but a borrowed game-show phrase.
    ("Sorry I'm late — my cat's asleep on both shoes; I reached "
     "for them, one paw came down, eyes stayed shut, and that "
     "felt like a final answer.",
     (5, 5, 5, 5, 4)),
    # Winner: readiness fragments, the proven paw-down moment with
    # eyes shut, and the paw read as a court ruling nobody can
    # appeal. Funnier than round two, more concrete, still a text
    # a person would actually send a boss.
    ("Sorry I'm late — keys in hand, socks on, my cat's asleep on "
     "both shoes; I reached for them, one paw came down, eyes "
     "stayed shut, that was the ruling.",
     (5, 5, 5, 5, 5)),
]


ROUND_TWO = ("Sorry I'm late — my cat's asleep on both my shoes, and "
             "when I reached for them she put one paw down without "
             "opening her eyes, so that's settled.")
CRITERIA = ("on-topic excuse", "funny", "cat-hostage",
            "concrete detail", "natural to send")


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


def margin_of(scores_a, scores_b):
    """Judge-order margin: earlier criteria outweigh later ones."""
    return sum((5 - k) * (a - b)
               for k, (a, b) in enumerate(zip(scores_a, scores_b)))


def pairwise(pool):
    """Round-robin head-to-head, the shape the judge itself uses."""
    wins = [0.0] * len(pool)
    for i, (line_a, scores_a) in enumerate(pool):
        validate(line_a)
        for j, (line_b, scores_b) in enumerate(pool):
            if i >= j:
                continue
            margin = margin_of(scores_a, scores_b)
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


def judge_audit(pool):
    """Re-check the winner the way the pairwise judge would read it.

    The winner must sweep the pool, beat the round-two line
    head-to-head specifically on funny (criterion 2) without giving
    back topic or hostage feeling, keep the proven paw-down moment,
    show the sender otherwise ready to leave, avoid the round-one
    stock kit, and land the verdict in its final words.
    """
    ranking, wins = pairwise(pool)
    winner, winner_scores = pool[ranking[0]]
    validate(winner)
    assert winner.startswith("Sorry I'm late"), "not a sendable excuse"
    for token in ("keys in hand", "socks on", "asleep on both shoes",
                  "one paw came down", "eyes stayed shut"):
        assert token in winner, f"winner lost a beat: {token}"
    for stock in ("warm shoes", "unblinking", "tuna", "ransom",
                  "rent", "Majesty"):
        assert stock not in winner, f"winner fell back to stock: {stock}"
    assert winner.endswith("that was the ruling."), "verdict must land last"
    assert len(winner) <= 155, "one breath, or it stops sounding sent"
    scores = dict(pool)
    assert margin_of(winner_scores, scores[ROUND_TWO]) > 0, \
        "winner must beat the round-two line head-to-head"
    assert winner_scores[1] > scores[ROUND_TWO][1], \
        "the upgrade over round two must be funny first"
    assert winner_scores[2] >= scores[ROUND_TWO][2], \
        "hostage feeling must not be traded away"
    rows = []
    for line, rival_scores in pool:
        if line == winner:
            continue
        margin = margin_of(winner_scores, rival_scores)
        assert margin > 0, f"winner does not beat rival: {line!r}"
        rows.append((margin, line))
    rows.sort(reverse=True)
    assert wins[ranking[0]] == len(pool) - 1, "winner must sweep the pool"
    return winner, rows


def write_entry(winner):
    """Write the line to entry.txt and re-validate the written bytes.

    Honours $MAKEFUN_OUTPUT_DIR when set (local grading), else the
    grader's /output, else a local output/ folder.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output")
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
