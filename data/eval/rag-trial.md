# Whole document against retrieved pieces, 20 documents with known answers

Written by `scripts/trial_rag.py`. Do not edit by hand. Rule: `docs/decisions.md`, Trial 4.

One model (deepseek-flash), one run, 300 questions per arm. Cost, at most: $1.14.

| | Whole document | Fixed-size pieces | Pieces by section |
|---|---|---|---|
| Limits, charges and waiting periods right | 157 of 216 (73%) | 153 of 216 (71%) | 151 of 216 (70%) |
| - Ireland | 89 of 122 (73%) | 87 of 122 (71%) | 85 of 122 (70%) |
| - Spain | 27 of 31 (87%) | 23 of 31 (74%) | 25 of 31 (81%) |
| - Portugal | 41 of 63 (65%) | 43 of 63 (68%) | 41 of 63 (65%) |
| Is it covered: right | 290 of 300 (97%) | 279 of 300 (93%) | 289 of 300 (96%) |
| Said something where the document is silent | 7 | 7 | 8 |
| Said "not stated" where the document says something | 3 | 13 | 2 |
| Quotes of the known answers present in the text shown | 383 of 383 (100%) | 341 of 383 (89%) | 370 of 383 (97%) |
| Characters shown per question, on average | 7,637 | 3,940 | 3,883 |
| No usable answer | 0 | 0 | 0 |

| Figures, two arms compared | Only the first right | Only the second right | By chance |
|---|---|---|---|
| `whole` against `simple` | 26 | 22 | p = 0.665 |
| `whole` against `sections` | 26 | 20 | p = 0.461 |
| `sections` against `simple` | 21 | 23 | p = 0.880 |
