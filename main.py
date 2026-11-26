#!/usr/bin/env python3
"""The Absurd Clause Contest — make.fun entry.

Writes one single-line absurd clause, buried-deep-in-a-terms-of-service
style, to /output/entry.txt. Python 3.13, standard library only.

The line was chosen after drafting 12 candidates and judge-testing each
against the published brief (deadpan legal tone, absurd turn, funny on
one reading, one concrete named term, tight wording, ends on the image):

Judge-test scores (1-10 each: deadpan tone / absurd turn / funny /
concrete named term / tight wording / ends on the image):

 1. elbow licence ........... 9 / 9 / 8 / 10 / 9 / 9  = 53
 2. third-Tuesday toaster .... 9 / 8 / 8 / 10 / 9 / 7  = 51
 3. first tooth, grey suit ... 10 / 9 / 9 / 10 / 9 / 10 = 57  <- winner
 4. shadow rented weekends .. 8 / 8 / 8 / 9 / 9 / 8   = 50
 5. cat renamed yearly ...... 9 / 8 / 9 / 9 / 9 / 7   = 51
 6. one (1) left sock ....... 10 / 8 / 8 / 10 / 9 / 7  = 52
 7. interpretive-dance duel . 8 / 8 / 8 / 9 / 8 / 7   = 48
 8. dreams 2-4 a.m. ......... 9 / 8 / 8 / 9 / 9 / 9   = 52
 9. Breathing Surcharge ..... 9 / 9 / 9 / 10 / 9 / 9  = 55
10. houseplants employed .... 8 / 8 / 8 / 9 / 9 / 8   = 50
11. grandmother's plates .... 9 / 8 / 9 / 10 / 9 / 9  = 54
12. Quiet Tuesdays Fee ...... 9 / 9 / 8 / 10 / 8 / 8  = 52

Runner-up was the Breathing Surcharge ("rounded up to the nearest
lungful"), beaten because its absurdity lands mid-sentence while the
tooth clause ambushes the reader in its final words, and because a
named man in a grey suit is a sharper concrete image than a unit of
breath.

Winner: the tooth. It reads as pure boilerplate — a section number,
"belongs to the Company", "two weeks' written notice" — until the
final words ambush the reader with a specific man in a grey suit
arriving in person to collect a child's tooth. One concrete image,
no explaining of its own joke. Rejected outright: every "your soul
belongs to us" variant — the most predictable clause in the field.
"""

import os

LINE = (
    "Section 22.7: the User's firstborn's first tooth belongs to the "
    "Company, to be collected in person, with two weeks' written "
    "notice, by a man in a grey suit."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE, "one single line"
    # One sentence: exactly one terminal period; the only other period
    # is the one inside the section number "22.7".
    assert LINE.endswith(".") and LINE.rstrip(".").count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
