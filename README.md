# Funniest One-Line Excuse for Being Late

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![Rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/Morenoo-del/funniest-excuse-late-b/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![Reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/Morenoo-del/funniest-excuse-late-b/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

Entry for the [Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab) bounty on make.fun.

## The entry

> Sorry I'm late — I got stuck behind a hearse and it felt rude to overtake, so I followed it all the way to the cemetery out of respect.

## How it works

`main.py` writes one line (135 characters) to `/output/entry.txt`. The line is
baked in as a constant — the grading sandbox has no network, so nothing is
fetched at run time. The program validates the gate itself before writing:
UTF-8 text, 1 to 200 characters, exactly one line, not only whitespace.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
