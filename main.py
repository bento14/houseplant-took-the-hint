#!/usr/bin/env python3
"""Make.fun entry: "My Houseplant Died, One Sentence: Its Funniest Excuse".

The brief: a program whose single output is one sentence, the excuse a
houseplant gives its owner for dying while the owner was on holiday.
Judged pairwise, criteria in order: (1) on-subject excuse, anything
else loses; (2) laugh out loud, a sharp surprise or absurd twist;
(3) the plant's own wry, petty or wounded voice on water, sunlight,
root rot or neglect while the owner was away; (4) a single clean
sentence that lands fast; (5) fresh, specific wording, no stock plant
puns or recycled excuse. Gate: /output/entry.txt is UTF-8 text of
1 to 200 characters, not only white space.

Method (copywriter skill): 25 candidates drafted before choosing,
because the first ideas are the obvious ones the whole field also
has; the field's titles confirm it (ice cube and sticky note, the
plastic fern watered twice, the cat got a sitter, the smug cactus).
Finalists were gated head-to-head sliced by the judge's five
criteria (eval-frameworks; see CANDIDATES.md), never on an aggregate
feeling, so a funny but off-subject line could not hide. The winner
claims unclaimed seasonal ground: the dead Christmas tree, which
gets strict daily watering instructions, against the living
houseplant beside it, which gets none. One reversal, no pun.

First draft:

    While you were on holiday, your sitter faithfully watered the
    dead Christmas tree in its bucket every day, so I, the living
    houseplant beside it, took the hint and died.

Second editing pass (copywriter 5-pass edit: structure, cuts,
clarity, voice, power). Structure: the sitter draft let the owner
off the hook, but the plant pleads to its owner, so the accusation
moves to "You left strict instructions" -- "strict" is the petty
detail, because it implies the plant got no instructions at all.
Cuts: "faithfully" and "while you were on holiday" as a front
clause both go; "every day of your holiday" carries the absence
and the schedule in five words. Clarity: who watered is implied by
the instructions and needs no naming. Voice, read aloud: the
commas around "the living houseplant beside it" are the wounded
pause before the surrender. Power: "took the hint" understates,
then "died" lands last and blunt. Final sentence, 165 chars:

    You left strict instructions to water the dead Christmas tree
    in its bucket every day of your holiday, so I, the living
    houseplant beside it, took the hint and died.
"""

import sys
from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")

# The accusation: strict daily care, arranged for a dead tree.
THE_ACCUSATION = (
    "You left strict instructions to water the dead Christmas tree "
    "in its bucket every day of your holiday,"
)
# The surrender: the living plant reads its ranking and acts on it.
THE_SURRENDER = "so I, the living houseplant beside it, took the hint and died."

ENTRY = f"{THE_ACCUSATION} {THE_SURRENDER}"


def validate_entry(text: str) -> None:
    if not text or text != text.strip():
        sys.exit("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        sys.exit(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single sentence on one line")
    if text.count(".") != 1 or not text.endswith("."):
        sys.exit("entry must be exactly one sentence ending in a full stop")
    lowered = text.lower()
    if "http" in lowered or "www." in lowered or "@" in text:
        sys.exit("entry must carry no links or account names")
    # Criterion 1 is a veto: the holiday absence and the death must both
    # be explicit in the sentence itself, never left to implication.
    if "holiday" not in lowered or "died" not in lowered:
        sys.exit("entry must name the holiday and the death explicitly")
    text.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
