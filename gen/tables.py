"""Writes src/tables.fn from the tables of RFC 3454 that Python holds."""

import stringprep as prep

TABLES = [
    ("spaces", "Table C.1.2: spaces beyond ASCII.", [prep.in_table_c12]),
    ("nothings", "Table B.1: signs that are mapped to nothing.", [prep.in_table_b1]),
    (
        "forbidden",
        "Tables C.1.2 to C.9: signs that a password must not have.",
        [
            prep.in_table_c12, prep.in_table_c21_c22,
            prep.in_table_c3, prep.in_table_c4, prep.in_table_c5,
            prep.in_table_c6, prep.in_table_c7, prep.in_table_c8,
            prep.in_table_c9,
        ],
    ),
    ("unknowns", "Table A.1: signs that Unicode 3.2 did not know.", [prep.in_table_a1]),
    ("rights", "Table D.1: signs written from right to left.", [prep.in_table_d1]),
    ("lefts", "Table D.2: signs written from left to right.", [prep.in_table_d2]),
]


def ranges(tests):
    start = None
    for code in range(0x110001):
        inside = code < 0x110000 and any(test(chr(code)) for test in tests)
        if inside and start is None:
            start = code
        if not inside and start is not None:
            yield start, code - 1
            start = None


def words(tests):
    last = 0
    for first, end in ranges(tests):
        yield format(first - last, "x")
        yield format(end - first, "x")
        last = end


with open("src/tables.fn", "w") as out:
    print("package scram", file=out)
    print("\n// Made by gen/tables.py. Each table has pairs of numbers in", file=out)
    print("// hexadecimal: the signs from the end of the last range to the", file=out)
    print("// start of the next, and from there to its end.", file=out)
    for name, what, tests in TABLES:
        lines, line = [], ""
        for word in words(tests):
            if len(line) + len(word) > 66:
                lines.append(line)
                line = ""
            line += word + " "
        lines.append(line)
        print(f"\n// {what}\nfn {name}() String {{", file=out)
        print("    " + " +\n        ".join(f'"{line}"' for line in lines), file=out)
        print("}", file=out)
