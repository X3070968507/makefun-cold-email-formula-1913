#!/usr/bin/env python3
"""Print and write a reusable cold email formula (<=1000 characters).

The formula is copy-paste ready for any product: five subject-line
variants, a personalized opener template with bracketed placeholders,
one clear call to action, and a short follow-up message.
"""

from pathlib import Path

ENTRY = """COLD EMAIL FORMULA — fill every [bracket], then send:

SUBJECT — pick one:
1. [FirstName], quick idea for [Company]
2. Saw [trigger] at [Company] — worth a look?
3. [Pain point] still eating [team]'s week?
4. How [similar company] cut [metric] by [X%]
5. 15 minutes on [result] for [Company]?

Hi [FirstName],

OPENER: Saw [trigger: launch / new hire / post] at [Company] — congrats. At your stage, [pain point] usually costs [X hours / $Y] a week.

[Product] helped [similar company] [result: e.g. cut reporting 4 hrs → 20 min], without [usual hassle]. It plugs into [tool they use], so no new workflow to learn.

Open to a 15-minute look on [day]? I'll show how it works for [Company] — and if it isn't a fit, I'll say so.

[Your name]
[Title], [Product]
P.S. Wrong person? Who owns [pain point] at [Company]?

FOLLOW-UP (3 days later):
Subject: Re: [original subject]
Hi [FirstName], bumping this in case it got buried. Want the 2-minute demo instead of a call? I'll send it over.
[Your name]
"""

REQUIRED_SECTIONS = ("SUBJECT", "OPENER", "FOLLOW-UP")
REQUIRED_PLACEHOLDERS = (
    "[FirstName]",
    "[Company]",
    "[Product]",
    "[pain point]",
    "[Your name]",
)


def self_check(text: str) -> None:
    """Fail loudly if the entry would miss the gate or the brief."""
    assert text.strip(), "entry is empty"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, limit is 1000"
    for section in REQUIRED_SECTIONS:
        assert section in text, f"missing section: {section}"
    for placeholder in REQUIRED_PLACEHOLDERS:
        assert placeholder in text, f"missing placeholder: {placeholder}"
    # Five numbered subject variants, and exactly one main call to action.
    for number in range(1, 6):
        assert f"\n{number}. " in text, f"missing subject variant {number}"
    assert text.count("15-minute look") == 1, "call to action must be single"


def main() -> None:
    self_check(ENTRY)
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
