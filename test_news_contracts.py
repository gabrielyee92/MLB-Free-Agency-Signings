"""Checks that the contract reader gets the right deal out of a story.

Run:  python -m unittest

The sentences are made up, but worded the way real stories are.
"""

import unittest

from news_contracts import parse_contract

CASES = [
    # (what it checks, text, years, total in $ millions)
    ("his old deal doesn't beat the new one, and a $MMM typo is read",
     "The Club re-signed Player on a four-year, $108MMM contract. There is an opt-out clause. "
     "He opted out of the last two years of the three-year, $75MM deal he signed before.", 4, 108),
    ("last year's guarantee doesn't win",
     "The Club and Player agreed to a two-year, $12MM contract. "
     "He played for the 2026 season on a $2MM guarantee.", 2, 12),
    ("a teammate's extension doesn't set the years",
     "The Club agreed to a one-year, $7MM deal with Player. It includes a $9.5MM club option "
     "with a $1MM buyout. The Club also gave Teammate a five-year extension.", 1, 7),
    ("guarantee given in the next sentence",
     "The Club announced a three-year deal with Player. He is reportedly guaranteed $51MM.", 3, 51),
    ("guarantee him", "Player signed a two-year contract that will guarantee him $55MM.", 2, 55),
    ("in guaranteed money",
     "Player agreed to an eight-year contract extension. The club option is worth $25MM. "
     "It will pay him $95MM in guaranteed money.", 8, 95),
    ("total known, length not; a prediction is ignored",
     "Player's deal is worth $45MM but the length isn't known. "
     "He was predicted to get a two-year deal worth $32MM.", None, 45),
    ("$X agreement plus incentives",
     "The Club added Player on a one-year deal. "
     "It's a $5MM agreement with another $4.5MM in incentives.", 1, 5),
    ("extra words before 'contract', then a salary",
     "Player agreed to a one-year major league contract. He will make $1.25MM.", 1, 1.25),
    ("one season's pay isn't the total of a longer deal",
     "Player will earn $8MM in 2027 and $18MM in 2028. "
     "The Club agreed to a six-year, $120MM deal with Player.", 6, 120),
    ("pay only, long deal: total left blank",
     "Player agreed to a six-year deal. He will earn $8MM in 2027.", 6, None),
    ("over two years", "Player agreed to a contract worth $17MM over two years.", 2, 17),
    ("plus a bonus clause", "Player's deal is for $11.5MM plus a bonus clause.", None, 11.5),
    ("minor-league deal: an old contract isn't his new one",
     "The Club signed Player to a minor league deal. He had been on a three-year, $33MM deal.",
     None, None),
    ("no terms yet", "The Club has signed Player. Terms have not been disclosed.", None, None),
]


class SigningTerms(unittest.TestCase):
    def test_cases(self):
        for name, text, years, total in CASES:
            with self.subTest(name):
                got = parse_contract(text, "signing")
                self.assertEqual((got["years"], got["total_m"]), (years, total))

    def test_arbitration(self):
        got = parse_contract("They agreed to a $1.35MM salary for next year.", "arbitration")
        self.assertEqual((got["years"], got["total_m"]), (1, 1.35))


if __name__ == "__main__":
    unittest.main()
