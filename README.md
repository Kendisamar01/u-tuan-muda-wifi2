# One Word for Your Wi-Fi

A tiny stdlib-only entry for the One Word for Your Wi-Fi bounty. `main.py`
writes one word to `entry.txt` in the grader's output directory.

## Run

    python3 main.py

By default the target is `/output/entry.txt`. For a local test, set
`MAKEFUN_OUTPUT_DIR` to any directory, for example:

    MAKEFUN_OUTPUT_DIR=out python3 main.py

The file is written directly with `Path.write_bytes`, so it gets ordinary
default permissions rather than the restrictive mode that temporary-file
helpers produce.

## Validation

The program checks the word before writing: it is UTF-8, one to sixty-four
characters, no whitespace, no control characters, and short enough (twenty
characters or fewer) for the competition gate.

## The word

**Gaslighter** — the bars say "connected," the pages say otherwise, and you
start doubting your own eyes. It is a real thing home Wi-Fi does and a real
thing you can laugh at.

Eight candidates were considered:

- Flaky — accurate, but the first word everyone types.
- Haunted — funny, yet a familiar joke about dying signal.
- Ghosting — good image of a connection that vanishes without a word.
- Diva — captures the need to be coddled, but a well-worn comparison.
- Saboteur — strong on calls and deadlines, narrower than the everyday lie.
- Mirage — full bars that never deliver anything, a little too quiet.
- Spiteful — recognisable timing, but softer as a punchline.
- Gaslighter — chosen: instant joke, everyday truth, fresh angle.
