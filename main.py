"""Count CSV fields per line by the brief's scanner.

A double-quote toggles the inside-quotes flag, except that a doubled
double-quote inside quotes is one literal quote and leaves the flag on.
A comma outside quotes ends a field, so a line's field count is one
more than its outside-quote commas; an empty line has one field.

Observation: a doubled quote is an adjacent pair, so no comma can sit
between its two quotes. Consuming the pair as a literal therefore
leaves the flag in exactly the state that toggling twice would. Hence
a comma is a field boundary exactly when an even number of
double-quotes precede it on its line, and splitting the line at the
double-quotes puts the outside-quote text in the even-indexed pieces.

Only three bytes matter -- comma, double-quote and LF -- so the file
is handled as bytes: other scripts' commas and quotation marks, a
byte-order mark, NULs and every other separator character are inert,
and lines end at LF alone.
"""

import os


def field_count(line):
    """Fields in one line (bytes, without its LF)."""
    if b'"' not in line:
        return line.count(b",") + 1
    pieces = line.split(b'"')
    commas = 0
    for index in range(0, len(pieces), 2):
        commas += pieces[index].count(b",")
    return commas + 1


def main():
    names = [name for name in os.listdir("/input") if name.endswith(".in")]
    name = names[0]
    with open(os.path.join("/input", name), "rb") as handle:
        data = handle.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        # Every line ends with an LF, the last one too, and no further
        # line follows it; drop only the piece after that final LF,
        # keeping any genuinely empty last line before it.
        lines.pop()
    count = field_count
    answers = [str(count(line)) for line in lines]
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join("/output", out_name), "wb") as handle:
        if answers:
            handle.write(("\n".join(answers) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
