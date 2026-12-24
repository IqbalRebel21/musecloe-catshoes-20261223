"""Tests for the cat-on-the-shoes one-line excuse, round two.

The judged entry is the single line main.py writes to /output/entry.txt.
These tests pin the gate (UTF-8, one line, 1-159 characters), the
winner the pairwise round-robin must select, and its distance from
the round-one stock-detail line, without changing the entry itself.
"""

import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "entry_main", os.path.join(HERE, "main.py"))
entry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(entry)

WINNER = ("Sorry I'm late — my cat's asleep on both my shoes, and when I "
          "reached for them she put one paw down without opening her "
          "eyes, so that's settled.")
ROUND_ONE = ("Sorry I'm late: my cat is sitting on both warm shoes, staring "
             "unblinking, and has rejected tuna, treats, and begging — my "
             "9 a.m. meeting is the ransom.")


def test_winner_is_the_paw_down_line():
    ranking, _wins = entry.pairwise(entry.POOL)
    assert entry.POOL[ranking[0]][0] == WINNER


def test_winner_beats_round_one_line_head_to_head():
    scores = dict(entry.POOL)
    margin = sum((5 - k) * (a - b) for k, (a, b) in enumerate(
        zip(scores[WINNER], scores[ROUND_ONE])))
    assert margin > 0


def test_winner_passes_the_gate():
    assert entry.validate(WINNER) == WINNER
    assert 1 <= len(WINNER) <= 159
    assert "\n" not in WINNER and "\r" not in WINNER
    WINNER.encode("utf-8")


def test_every_candidate_passes_the_gate():
    for line, _scores in entry.POOL:
        assert entry.validate(line) == line


def test_winner_avoids_stock_details():
    for stock in ("warm shoes", "unblinking", "tuna", "ransom"):
        assert stock not in WINNER


def test_winner_length_and_moment():
    assert len(WINNER) == 144
    assert WINNER.endswith("so that's settled.")
    for token in ("both my shoes", "one paw down",
                  "without opening her eyes"):
        assert token in WINNER


def test_pairwise_is_a_full_round_robin():
    ranking, wins = entry.pairwise(entry.POOL)
    assert sorted(ranking) == list(range(len(entry.POOL)))
    pairs = len(entry.POOL) * (len(entry.POOL) - 1) / 2
    assert sum(wins) == pairs
    assert wins[ranking[0]] == len(entry.POOL) - 1


def test_validate_rejects_gate_violations():
    bad_lines = [
        "",
        "   ",
        "Sorry I'm late\nmy cat is on my shoes",
        "x" * 160,
        "Sorry I'm late, my dog ate my homework.",
    ]
    for bad in bad_lines:
        try:
            entry.validate(bad)
        except AssertionError:
            continue
        raise AssertionError(f"validate accepted {bad!r}")


def test_pairwise_is_deterministic():
    first_ranking, first_wins = entry.pairwise(entry.POOL)
    second_ranking, second_wins = entry.pairwise(entry.POOL)
    assert first_ranking == second_ranking
    assert first_wins == second_wins


def test_judge_audit_agrees_with_pairwise():
    winner, rows = entry.judge_audit(entry.POOL)
    assert winner == WINNER
    assert len(rows) == len(entry.POOL) - 1
    assert all(margin > 0 for margin, _line in rows)
