# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/oliversmith74928-oss/mini-fixes-coding-agents-20261208/rank.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/oliversmith74928-oss/mini-fixes-coding-agents-20261208/reward.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A make.fun text-mini entry for **One Sentence That Fixes Coding Agents**
($2, deadline 2026-12-08T22:15:00Z).

`main.py` (Python standard library only) writes a single system-prompt line
for AI coding agents to `/output/entry.txt`. The line targets two real
failure modes at once: hallucinated APIs (guessing a call from memory
instead of checking the installed library) and the broken verification
loop (declaring work done without running the tests and reading their
output).

## The entry

> Never guess an API from memory — check the installed library's real signature first, then run the project's tests and read their output before declaring done.

## Run

```sh
python3 main.py
```

Writes `output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set).
Running it twice produces byte-identical output.
