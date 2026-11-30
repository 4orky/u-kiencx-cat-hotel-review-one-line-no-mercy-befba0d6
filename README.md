# Cat Hotel Review: One Line, No Mercy

[![make.fun](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![rank](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/4orky/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/rank.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![reward](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/4orky/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/reward.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)

Entry for the [make.fun cat hotel review bounty](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6): one line, at most 159 characters, written in a cat's voice, reviewing its human the way a guest would review a hotel stay.

## The line

> I left a hairball in the lobby as a tip; the staff screamed, so I docked a star. See the guest book.

100 characters. The setup is a hotel scene (lobby, tip, staff, guest book), the punch is a hairball left as a tip, and the cat's revenge is a docked star — which is what a hotel review is for.

## How the program picks it

`main.py` runs in two passes instead of printing a fixed string:

1. **First pass — a ballot of thirteen hand-written candidates.** Each one was written against the judge brief and scored 0–5 on its five lenses, in the brief's own order: a real cat hotel review, humour weighed hardest, freshness, the cat's voice, economy. The hairball line wins the ballot at 23/25, one point clear of the laptop-bed and pspsps lines at 22. The ballot deliberately avoids the brief's banned clichés (no knocked glass, no 3am feeding, no cardboard box).
2. **Second pass — one real revision.** The winning line as first written trailed off on a passive note ("which I have noted in the guest book"). The revision replaces it with retaliation ("so I docked a star") and keeps the guest book as a short sign-off ("See the guest book."). The revised line scores 24/25.
3. **A gate audit before anything is written.** The program checks the ballot itself (at least 10 distinct lines, every score in range, every line within 1–159 characters and on a single row) and the revised line against the entry gate (length, single line, at least two hotel words, a feline detail, no banned cliché). The file is then written to `/output/entry.txt` and read back to confirm the bytes round-trip exactly.

## Run it

```sh
python3 main.py
```

It prints the full ballot with scores, the winner and its margin, the revision, then writes `/output/entry.txt` (100 bytes, no trailing newline).

## License

MIT — see [LICENSE](LICENSE).
