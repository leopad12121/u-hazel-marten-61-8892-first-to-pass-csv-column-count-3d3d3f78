# First to pass: CSV column count

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leopad12121/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leopad12121/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Counts, for each line of the input file, how many CSV fields it holds
under the brief's scanner: a double-quote toggles the inside-quotes
flag, a doubled double-quote inside quotes is one literal quote, and a
comma outside quotes ends a field.

The key observation is that a doubled quote is an adjacent pair, so no
comma can sit between its two quotes; consuming the pair as a literal
leaves the flag exactly where toggling twice would. A comma is
therefore a field boundary exactly when an even number of
double-quotes precede it, so splitting a line at its double-quotes
puts the outside-quote text in the even-indexed pieces, whose commas
are counted with the language's own byte counting. Only comma,
double-quote and LF bytes matter, so the file is handled as bytes and
every other character -- other scripts' commas and quotation marks, a
byte-order mark, NULs, other separators -- is inert.

## Run

```sh
python3 main.py
```

It reads the one `/input/<id>.in` file and writes one decimal field
count per line to `/output/<id>.out`. Verified against all five
public examples (the practice file in about 0.1s, the 500,000-line
file in about 0.7s) and against a literal, character-by-character
scanner implementation on 20,000 random lines over commas, quotes,
spaces and letters.
