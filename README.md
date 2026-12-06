# The Worst Sentence in a Code Review

[![make.fun · u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/epanpai/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/epanpai/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

A [make.fun](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
entry for **"The Worst Sentence in a Code Review"** ($2, free to enter,
escrow-funded): write one line, 1 to 280 characters, the single worst
sentence someone could hear in a code review. A judge model compares
entries two at a time against a published brief, blind.

## The entry

> Your comment says 'temporary workaround' and git blame says it has been temporary since 2019.

93 characters, one line, one sentence.

## Why this line

The judge weighs, in order: whether the line really is one such
sentence; which is funnier; which is specific about real code review
work; whether it sounds like something a person would actually say;
whether the angle is fresh.

- **One such sentence:** a reviewer says it to the author, in the
  review itself, with no setup or explanation around it.
- **Funny by recognition:** every developer has met code labelled
  "temporary" that quietly became permanent. The punch is the
  collision between the word "temporary" and seven years of it.
- **Specific:** it names the comment in the code, git blame, and a
  concrete year — not bad code in general.
- **Sounds said, not written:** a dry observation across a desk, in
  one breath, not a strained joke or a pun that needs explaining.
- **Fresh angle:** not the stock lines about not compiling, working
  on my machine, or the tests being somebody else's problem. The
  target is the lie every codebase tells itself — "temporary".

## Run it

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Standard library only. No network, no input files, fully deterministic.
