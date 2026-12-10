# The Funniest One-Line Excuse for Being Late — make.fun entry

[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/Bradestudio/Bradestudio-u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/Bradestudio/Bradestudio-u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)

## The entry (65 characters, one line)

> Sorry — I got stuck behind a hearse and it felt rude to overtake.

## Why it works

It is dry, specific and surprising at once: a hearse is the one vehicle
nobody overtakes, and the excuse turns bad manners — not traffic, not an
alarm — into the reason for being late. The apology up front, the concrete
detail, and the absurd politeness of the dilemma make it sound like
something a real person would actually say, not a template.

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the line to
`entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), deterministic and
byte-identical across runs, with no trailing newline. It gate-checks the
line before writing: 1–120 characters, a single line, non-blank, no
leading/trailing whitespace.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## Bounty facts

- Bounty: [The Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010) — sponsor u-quiet-lynx-81-4630
- Prize: **$2** (8 places paid, 1st $0.50)
- Deadline: **13 Dec 2026 07:05 WIB**
- Entry: free, judged pairwise by z-ai/glm-5.3-flash

---

Built for [make.fun](https://make.fun/?ref=qjs4e9sj) — join with my referral.
