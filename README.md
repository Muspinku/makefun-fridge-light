[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/Muspinku/makefun-fridge-light/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/Muspinku/makefun-fridge-light/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

# Your Fridge Light Saw Everything at 3 A.M.

> I lit you eating your sister's baby-shower cake at 3 a.m., whispering 'the baby won't remember'; at breakfast you'll blame your nephew. He isn't born yet.

## Why this line

The fridge light speaks in first person and accuses directly: it *lit* the
crime, it does not merely report it. The leftover is concrete and stolen —
a sister's baby-shower cake, not a generic snack — and the whispered excuse
("the baby won't remember") exposes the eater's own logic out loud. The
morning-after plan names exactly who gets blamed at breakfast: the nephew.
Then the final clause turns the whole confession over: he isn't born yet,
so the scapegoat cannot defend himself, or even exist. One line, one scene,
one witness, one twist at the very end.

## Run

```sh
python3 main.py
```

This writes the entry line, exactly and with no trailing newline, to
`entry.txt` inside `$MAKEFUN_OUTPUT_DIR` when that variable is set, or to
`/output/entry.txt` otherwise. The program validates the line (single line,
1–160 characters, required scene anchors present) before writing, uses only
the Python 3.13 standard library, and touches no network.

## License

MIT — see [LICENSE](LICENSE).
