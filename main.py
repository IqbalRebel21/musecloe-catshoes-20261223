"""One-line excuse: late because the cat is asleep on the shoes.

Judge criteria, in the order a pairwise judge weighs them:
1. On topic: a real excuse for being late, cat and shoes present.
2. Funny: the line itself should earn the laugh, not a stock joke.
3. Cat-hostage feeling: the sender is plainly not in charge.
4. Concrete detail: one small visual moment, not a list of props.
5. Natural to send: it sounds like a text a person would send.

Gate: entry.txt must be UTF-8, 1-159 characters, one line.

Direction kept from earlier rounds: one small moment -- reach for
the shoes, one paw comes down, eyes stay shut -- instead of a stack
of stock details. The final line adds the readiness contrast (keys
in hand, socks on, stopped only at the feet) and closes by reading
the paw as a court ruling nobody can appeal.
"""

import os
import sys

# Candidate pool: (line, scores) with scores in judge order --
# on-topic, funny, cat-hostage, concrete detail, natural to send;
# each scored 1-5.
POOL = [
    # Generic first idea: on topic, nothing to laugh at.
    ("Sorry I'm late, my cat sat on my shoes and won't move.",
     (5, 2, 2, 2, 5)),
    # Stacked stock details: reads assembled, not sent.
    ("Sorry I'm late: my cat is sitting on both warm shoes, "
     "staring unblinking, and has rejected tuna and begging.",
     (5, 4, 5, 5, 3)),
    # Earlier shape: the proven moment, but the close only charms.
    ("Sorry I'm late — my cat's asleep on both my shoes, and when "
     "I reached for them she put one paw down without opening her "
     "eyes, so that's settled.",
     (5, 4, 5, 5, 5)),
    # Paw as snooze button: the simile explains itself.
    ("Sorry I'm late — my cat's asleep on both my shoes and just "
     "put one paw down, eyes shut, like hitting snooze on my "
     "whole morning.",
     (5, 5, 5, 4, 4)),
    # Readiness contrast with the soft close kept: proves the
    # opening alone is not the upgrade, the verdict is.
    ("Sorry I'm late — keys in hand, socks on, my cat's asleep on "
     "both shoes; I reached for them, one paw came down, eyes "
     "stayed shut, so that's settled.",
     (5, 4, 5, 5, 5)),
    # Final line: readiness fragments, the paw-down moment with
    # eyes shut, and the paw read as a ruling. Funnier than the
    # soft close, more concrete, still sendable to a boss.
    ("Sorry I'm late — keys in hand, socks on, my cat's asleep on "
     "both shoes; I reached for them, one paw came down, eyes "
     "stayed shut, that was the ruling.",
     (5, 5, 5, 5, 5)),
]

FINAL_TOKENS = (
    "keys in hand",
    "socks on",
    "asleep on both shoes",
    "one paw came down",
    "eyes stayed shut",
    "that was the ruling",
)
STOCK_WORDS = ("warm shoes", "unblinking", "tuna", "ransom", "rent")


def validate(line):
    """Gate check: UTF-8, 1-159 characters, one line, on topic."""
    assert isinstance(line, str) and line.strip(), "entry is blank"
    assert line == line.strip(), "no leading/trailing space"
    assert "  " not in line, "no double spaces"
    assert "\n" not in line and "\r" not in line, "one line only"
    assert 1 <= len(line) <= 159, (
        f"entry is {len(line)} chars, gate is 1-159")
    line.encode("utf-8")
    low = line.lower()
    assert "cat" in low and "shoe" in low, "entry is off topic"
    assert "late" in low, "entry is not an excuse for being late"
    return line


def score(scores):
    """Weighted total: earlier judge criteria outweigh later ones."""
    return sum((5 - index) * value
               for index, value in enumerate(scores))


def choose(pool):
    """Validate every candidate, then pick the highest score.

    Ties break toward the shorter text, matching the smaller-text
    preference in the competition rules.
    """
    for line, _scores in pool:
        validate(line)
    ranked = sorted(pool, key=lambda item: (-score(item[1]),
                                             len(item[0])))
    winner, winner_scores = ranked[0]
    for rival, rival_scores in ranked[1:]:
        assert score(winner_scores) > score(rival_scores), (
            f"winner does not beat rival: {rival!r}")
    assert winner.startswith("Sorry I'm late"), "not a sendable excuse"
    for token in FINAL_TOKENS:
        assert token in winner, f"winner lost a beat: {token}"
    for stock in STOCK_WORDS:
        assert stock not in winner, f"winner fell back to stock: {stock}"
    assert winner.endswith("that was the ruling."), (
        "the verdict must land last")
    return winner


def write_entry(line):
    """Write entry.txt under $MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == line, "written bytes differ from the winner"
    validate(written)
    return path


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    winner = choose(POOL)
    if "--report" in argv:
        for line, scores in sorted(
                POOL, key=lambda item: (-score(item[1]), len(item[0]))):
            print(f"score={score(scores):3d} chars={len(line):3d} {line}")
    write_entry(winner)
    print(winner)
    return 0


if __name__ == "__main__":
    sys.exit(main())
