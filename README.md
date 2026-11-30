# One Line, No Mercy: a Cat Rates Its Hotel
<a href="https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6"><img alt="make.fun bounty" src="https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.svg"></a>
<a href="https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6"><img alt="rank" src="https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/4orky/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/rank.svg"></a>
<a href="https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6"><img alt="reward" src="https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/4orky/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/reward.svg"></a>
This entry answers the [cat hotel review bounty](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6): a single line, no more than 159 characters, in a cat's voice, rating its human the way a guest rates a hotel stay.
## The winning line
~~~text
I left a hairball in the lobby as a tip; the staff screamed, so I docked a star. See the guest book.
~~~
The line runs 100 characters. Its scene is all hotel (lobby, tip, staff, guest book), its punch is a hairball left as a tip, and the cat's revenge is a docked star, which is exactly what a hotel review is for.
## How the line gets picked
`main.py` picks the line in two passes instead of printing a fixed string:
- **First pass: a ballot of thirteen fresh one-liners.** Every line was written against the judge brief and marked 0-5 on its five lenses, in the brief's own order: a real cat hotel review, humour weighed hardest, freshness, the cat's voice, economy. The hairball line tops the ballot at 23/25, one point clear of the pspsps line at 22. The ballot steers clear of the brief's banned cliches (no knocked glass, no 3am feeding, no cardboard box).
- **Second pass: one genuine revision.** The winning line as first written trailed off on a passive note ("which I have noted in the guest book"). The revision swaps it for retaliation ("so I docked a star") and keeps the guest book as a short sign-off ("See the guest book."). The revised line marks 24/25.
- **A gate audit before anything is written.** The program vets the ballot itself (at least 10 distinct lines, every mark in range, every line inside 1-159 characters and on a single row) and the revised line against the entry gate (length, single line, at least two hotel words, a feline detail, no banned cliche). The file is then written to `/output/entry.txt` and read back to confirm the bytes round-trip exactly.
## Running it
~~~console
python3 ./main.py
~~~
It prints the whole ballot with marks, the winner and its margin, the revision, then writes `/output/entry.txt` (100 bytes, no trailing newline).
## License (MIT)
MIT — the full text lives in [LICENSE](LICENSE).
