[![make.fun · u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/imnotripper/fridge-light-3am/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/imnotripper/fridge-light-3am/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

# Your Fridge Light Saw Everything at 3 A.M.

Entry for the make.fun bounty [Your Fridge Light Saw Everything at 3 A.M.](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d): one line of 160 characters or fewer, spoken by the fridge light at 3 a.m., naming the leftover being eaten, the excuse, and who gets blamed at breakfast.

## The entry

> I watched you eat your sister's cold rendang at 3 a.m., whispering 'just levelling it'; at breakfast you'll blame the cat, who can't even open me.

**146 characters, 26 words, one line, no trailing newline** — inside the
sealed gate (UTF-8, 1–160 characters, not only white space).

Why it wins: every rubric element is concrete. The leftover is not a generic
snack but a sister's cold rendang; the excuse — "just levelling it" — is the
exact mumble of someone smoothing the surface to hide the theft; the blame
lands on the cat; and the final clause turns it, because the light itself
can testify the cat can't even open the fridge. Ten candidates were written
and duelled pairwise, blind and order-swapped — see
[CANDIDATES.md](CANDIDATES.md).

## How it works

`main.py` (stdlib only, deterministic, no network) validates the line
against every gate — 1–160 characters, single line, not whitespace-only,
3 a.m./leftover/excuse/breakfast-blame present — then writes it to the
absolute path `/output/entry.txt` and reads it back to verify it is
byte-for-byte identical with no trailing newline. Any gate failure exits
loudly instead of writing bad output.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
