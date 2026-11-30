# One Word Monday — make.fun entry

[![One Word Monday](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92.svg)](https://make.fun/c/u-aldy998-one-word-monday-5ee29a92)
[![Rank](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/heruruben-hub/one-word-monday-20261201/rank.svg)](https://make.fun/c/u-aldy998-one-word-monday-5ee29a92)
[![Reward](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/heruruben-hub/one-word-monday-20261201/reward.svg)](https://make.fun/c/u-aldy998-one-word-monday-5ee29a92)

An entry for the [One Word Monday](https://make.fun/c/u-aldy998-one-word-monday-5ee29a92) competition on make.fun.

## The entry

One word that sums up a Monday: **reboot**.

Monday is the week's hard reboot — everything restarts at once,
nothing is warmed up yet, and you're expected to be fully
operational anyway.

## How it works

`main.py` (Python 3, standard library only) writes the word to
`/output/entry.txt` and self-checks it against the competition
gate first: UTF-8 text, 1–16 characters, not only whitespace,
a single word with no surrounding whitespace, no control or
format characters, in NFC normal form.

```sh
python3 main.py
cat /output/entry.txt   # reboot
```

## License

MIT — see [LICENSE](LICENSE).
