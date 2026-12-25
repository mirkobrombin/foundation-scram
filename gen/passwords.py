"""Writes testdata/passwords.txt: passwords and what SASLprep makes of them.

Each line holds both as hexadecimal code points. `!` stands for a refusal."""

import random
import stringprep as prep
import unicodedata

OLD = unicodedata.ucd_3_2_0
FORBIDDEN = [
    prep.in_table_a1, prep.in_table_c12, prep.in_table_c21_c22,
    prep.in_table_c3, prep.in_table_c4, prep.in_table_c5, prep.in_table_c6,
    prep.in_table_c7, prep.in_table_c8, prep.in_table_c9,
]


def prepare(word):
    word = "".join(
        " " if prep.in_table_c12(sign) else sign
        for sign in word
        if prep.in_table_c12(sign) or not prep.in_table_b1(sign)
    )
    word = OLD.normalize("NFKC", word)
    if any(test(sign) for sign in word for test in FORBIDDEN):
        return None
    if any(map(prep.in_table_d1, word)):
        if any(map(prep.in_table_d2, word)):
            return None
        if not (prep.in_table_d1(word[0]) and prep.in_table_d1(word[-1])):
            return None
    return word


def show(word):
    if word is None:
        return "!"
    return ",".join(format(ord(sign), "x") for sign in word) or "-"


random.seed(4013)
POOLS = [
    range(32, 127), range(0xA0, 0x250), range(0x300, 0x370), range(0x5D0, 0x5EB),
    range(0x620, 0x64B), range(0x2000, 0x2070), range(0x2100, 0x2140),
    range(0xFF00, 0xFFF0), range(0x1F600, 0x1F650), range(0x1D400, 0x1D500),
]
with open("testdata/passwords.txt", "w") as out:
    words = ["I\u00adX", "user", "USER", "\u00aa", "\u2168", "\x07", "\u06271"]
    for _ in range(600):
        pools = random.sample(POOLS, random.choice([1, 1, 2, 3]))
        size = random.randint(1, 8)
        words.append("".join(chr(random.choice(random.choice(pools))) for _ in range(size)))
    for word in words:
        print(show(word), show(prepare(word)), file=out)
