#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

A small deterministic program that picks the funniest one-line excuse for
being late to work from a curated candidate list, scored against the
published judge brief, and writes it to /output/entry.txt.

Scoring follows the judge's own criteria, most important first:
  1. reads as a real excuse for being late to work, funny in one line
  2. earns its laugh in the words themselves, no setup, no explanation
  3. keeps a straight face: something a person would actually say to a boss
     while stretching the truth as far as it will go
  4. finds a premise the rest of the field will not use
     (not the alarm, the traffic, or the dog)
  5. stays tight, nothing bolted on just to fill the line

Weights mirror that order: excuse x3, laugh x3, straight-face x2,
novelty x2, tightness x1. Ties break toward the shorter line.
The winner is written verbatim; the gate (1-159 UTF-8 chars, not only
whitespace) is checked here too, so a bad pick fails loudly instead of
shipping an invalid entry.
"""

import os
import sys

# (line, excuse, laugh, straight_face, novelty, tightness)
CANDIDATES = [
    (
        "I got stuck in a revolving door with a delivery driver \u2014 we spent "
        "twenty minutes taking turns being polite.",
        9, 9, 9, 9, 8,
    ),
    (
        "A goose claimed my driveway as its territory this morning, and I "
        "respect the chain of command.",
        9, 8, 8, 10, 9,
    ),
    (
        "I got stuck behind a funeral procession for a man I didn't know, "
        "and it felt rude to overtake.",
        9, 8, 8, 8, 9,
    ),
    (
        "The lift stopped between floors with a man rehearsing his wedding "
        "vows, and I couldn't just leave him mid-proposal.",
        9, 8, 9, 8, 8,
    ),
    (
        "My GPS rerouted me through a parade and the marching band adopted me.",
        8, 8, 7, 9, 9,
    ),
    (
        "I was held hostage by my own duvet this morning. It had me in a "
        "chokehold and I lost the negotiation.",
        8, 7, 8, 6, 8,
    ),
    (
        "My smart fridge locked the kitchen until I agreed to its software "
        "update, and it negotiates harder than you do.",
        7, 7, 6, 9, 7,
    ),
    (
        "Sorry I'm late \u2014 my mirror and I disagreed about whether I was "
        "ready, and the mirror won.",
        8, 5, 7, 6, 8,
    ),
]

WEIGHTS = (3, 3, 2, 2, 1)  # excuse, laugh, straight face, novelty, tightness


def score(candidate):
    line, *marks = candidate
    return sum(m * w for m, w in zip(marks, WEIGHTS))


def pick_best(candidates):
    # Highest score wins; ties break toward the shorter line.
    return max(candidates, key=lambda c: (score(c), -len(c[0])))


def main():
    line, *marks = pick_best(CANDIDATES)
    total = score((line, *marks))
    chars = len(line.encode("utf-8"))

    # The gate, checked here before anything is written.
    if not (1 <= len(line) <= 159):
        print(f"FAIL: line is {len(line)} characters, gate needs 1-159",
              file=sys.stderr)
        return 1
    if not line.strip():
        print("FAIL: line is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)

    print(f"score: {total}  chars: {len(line)}  bytes: {chars}")
    print(f"wrote {out_path}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
