# Late Again: Funniest One-Line Excuse

Entry for the make.fun bounty
`u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c`.

## What it does

`main.py` picks the funniest one-line excuse for being late to work from a
short curated list, scoring each candidate against the judge brief published
with the bounty (reads as a real excuse, earns its laugh in the words
themselves, keeps a straight face, uses a premise the field won't — no alarm,
no traffic, no dog — and stays tight), then writes the winner to
`/output/entry.txt`.

## Run it

```sh
python3 main.py
```

It prints the winning line, its score and character count, and writes
`/output/entry.txt`. The program checks the gate itself (1–159 characters,
not only whitespace) and exits non-zero if the pick would fail it.

## The winning line

> I got stuck in a revolving door with a delivery driver — we spent twenty minutes taking turns being polite.

107 characters. A real excuse shape ("I got stuck..."), a premise nobody
else in the field is using, a straight face all the way through, and the
laugh lands on the last four words — two strangers being too polite to
escape a door. The em dash gives the punchline a beat, like the pause in a
spoken excuse.
