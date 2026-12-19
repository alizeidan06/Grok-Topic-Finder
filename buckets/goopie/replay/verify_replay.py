"""Verify the recorded run and print the original four-part brief."""

import json
import re
from collections import Counter
from pathlib import Path


REPLAY = Path(__file__).resolve().parent
REVIEWERS = {"goopie", "sensblox", "viewer"}
WEIGHTS = (5, 4, 3, 2, 1)


def require(condition, message):
    if not condition:
        raise SystemExit(f"Replay check failed: {message}")


def rank(ballots, eligible, prior_points=None):
    prior_points = prior_points or {}
    require(set(ballots) == REVIEWERS, "expected three distinct reviewer roles")
    points = Counter()
    nominations = Counter()
    for reviewer, ballot in ballots.items():
        require(len(ballot) == 5 and len(set(ballot)) == 5, f"invalid {reviewer} ballot")
        require(set(ballot) <= eligible, f"ineligible candidate on {reviewer} ballot")
        nominations.update(ballot)
        for candidate, weight in zip(ballot, WEIGHTS):
            points[candidate] += weight
    order = sorted(
        points,
        key=lambda candidate: (
            -points[candidate],
            -nominations[candidate],
            -prior_points.get(candidate, 0),
            candidate,
        ),
    )
    return order[:5], points, nominations


def main():
    sources = (REPLAY / "SOURCE-RECORD.md").read_text(encoding="utf-8")
    source_ids = [int(value) for value in re.findall(r"^(\d+)\. \[", sources, re.M)]
    require(source_ids == list(range(1, 27)), "expected one source entry per route, in order")

    ballots = json.loads((REPLAY / "ballots.json").read_text(encoding="utf-8"))
    initial, initial_points, _ = rank(ballots["initial"], set(source_ids))
    require(initial == [26, 5, 3, 16, 4], f"initial shortlist was {initial}")
    challenger = ballots["challenger"]
    require(challenger == 21 and challenger not in initial, "unexpected challenger")

    finalists, final_points, nominations = rank(
        ballots["final"], set(initial) | {challenger}, initial_points
    )
    require(finalists == [26, 5, 21, 3, 4], f"final shortlist was {finalists}")
    require(final_points[26] == 15 and nominations[26] == 3, "unexpected score for the recorded pick")

    review = (REPLAY / "REVIEW-RECORD.md").read_text(encoding="utf-8")
    cards = {int(value) for value in re.findall(r"^\| (\d+) \|", review, re.M)}
    require(cards == set(initial) | {challenger}, "review cards differ from the debate pool")

    brief = (REPLAY / "EXPECTED-BRIEF.md").read_text(encoding="utf-8")
    require(brief.startswith("## The Grocery Train\n"), "brief differs from the recorded pick")
    print(brief, end="")


if __name__ == "__main__":
    main()
