# SPDX-License-Identifier: MIT
"""Your Shoes' Funniest One-Line Complaint About You.

Brief, in order: one line of 1 to 280 characters, voiced by the
entrant's shoes about the wearer; funny first, landing as a real
punchline rather than a mild observation; human, a relatable
everyday habit called out in plain speech; original, a fresh angle
rather than a stock gag about walking or soles; sharp and specific,
concrete detail and tight phrasing over vague filler. Length for
its own sake does not count, and anything over 280 characters,
over one line, or empty fails the gate before judging starts.

Revision notes, honestly: the early angles were the obvious ones
-- sore feet, tight toes, being left by the door -- and every one
read as a stock sole gag the brief warns against. The line only
found its shape when the complaint stopped being about walking
and became an indictment: the shoe was misused as a tool, propping
open a paint can, by someone who then claimed the damage proved
it was waterproof. That quoted excuse does three jobs at once. It
gives the wearer a voice to hang herself with, it dates the crime
to before the ceremony, and it sets up the colour payoff, because
a white heel that has been in teal paint cannot walk an aisle
quietly or invisibly. The priest hearing the squelch is the
witness, and blaming the flower girl is the character note: Marla
is not sorry, she is delegating.

Why it fits the brief, criterion by criterion:

1. A shoes' complaint about its wearer: the speaker names itself
   a white wedding heel and addresses Marla directly, so no other
   narrator can be mistaken for it.
2. Funny: the punchline is the last clause. The damage was
   audible in front of a priest, and the wearer's response was
   to blame the smallest person at the wedding.
3. Human: everyone knows the type who uses the nearest object as
   a tool, declares it fine, and then finds someone else to
   carry the consequences.
4. Original: paint-can prop, quoted waterproof excuse, teal
   squelch down an aisle -- none of it is the walking/soles
   stock material the brief ranks last.
5. Sharp and specific: white, teal, priest, flower girl. Every
   noun is doing visual or moral work; there is no filler clause
   to cut without losing a beat of the story.

182 characters, inside the 1-to-280 gate, on one line.

Continuation revision, 28 Dec: re-read the champion line against
the five criteria and left its wording untouched -- the quoted
excuse, the named wearer and the flower-girl blame are the load-
bearing beats, and trimming any of them to save characters the
gate does not require would only flatten it. What changed is the
guard around it: the validator now also checks that the quoted
excuse opens and closes cleanly, so the wearer's own words stay
visibly hers and the shoe's narration stays visibly its own.
"""

import os

# The complaint itself, byte-exact. A white wedding heel is
# addressing Marla by name, so the voice is unmistakably the shoe
# and the accused is unmistakably the wearer.
SHOES_COMPLAINT = (
    "You used me to prop open the paint can and said "
    "'see, still waterproof,' Marla. I'm a white wedding heel. "
    "The priest heard my teal squelch down the aisle. "
    "You blamed the flower girl."
)

# The sealed gate: UTF-8 text of 1 to 280 characters, not only
# white space, exactly one line. The validator below guards that
# shape before anything is written, so a careless future edit to
# the line fails loudly here instead of failing the gate silently
# after submission.
MAX_COMPLAINT_CHARACTERS = 280


def validate_shoes_complaint(complaint: str) -> str:
    """Return the complaint unchanged, or fail before writing."""
    character_count = len(complaint)
    assert 1 <= character_count <= MAX_COMPLAINT_CHARACTERS, (
        f"complaint is {character_count} characters, "
        f"gate allows 1 to {MAX_COMPLAINT_CHARACTERS}"
    )
    assert complaint.strip(), "complaint is only white space"
    assert "\n" not in complaint and "\r" not in complaint, (
        "complaint must be a single line; the trailing newline "
        "is added only when writing the output file"
    )
    # Padding would silently waste the character budget and a tab
    # or control character would break the one-line shape on some
    # renderers, so reject both instead of trimming: the line must
    # start and end with its own text, exactly as judged.
    assert complaint == complaint.strip(), (
        "complaint has leading or trailing white space"
    )
    assert "  " not in complaint, "complaint contains a double space"
    assert all(character.isprintable() for character in complaint), (
        "complaint contains a tab or control character; "
        "one printable line only"
    )
    # Validate by name: the beats that carry the joke must all be
    # present, in story order -- the misuse, the quoted excuse,
    # the named wearer, the shoe naming itself, the witness, the
    # sensory payoff and the blame landing on the flower girl.
    # If a later edit drops or reorders one, this fails by name
    # rather than shipping a flatter line that still passes the
    # character gate.
    beats_in_order = (
        "prop open the paint can",
        "'see, still waterproof,'",
        "Marla",
        "white wedding heel",
        "The priest heard",
        "teal squelch down the aisle",
        "You blamed the flower girl.",
    )
    position = -1
    for beat in beats_in_order:
        found_at = complaint.find(beat, position + 1)
        assert found_at > position, (
            f"complaint lost or reordered the beat: {beat!r}"
        )
        position = found_at
    assert complaint.endswith("."), (
        "complaint must end on its punchline's full stop"
    )
    # The quoted excuse is the wearer's voice inside the shoe's:
    # exactly one opening and one closing single quote around it,
    # with the apostrophe in "I'm" left as the shoe's own.
    assert complaint.count("'see, still waterproof,'") == 1, (
        "the quoted waterproof excuse must appear exactly once"
    )
    assert complaint.count("'") == 3, (
        "expected the quote pair plus the apostrophe in I'm"
    )
    return complaint


def main() -> None:
    validated_complaint = validate_shoes_complaint(SHOES_COMPLAINT)
    output_text = validated_complaint + "\n"
    # Encoding guard: the gate is UTF-8 text, so prove the exact
    # bytes round-trip before writing; newline="\n" below then
    # stops the platform from translating that single trailing
    # newline into CRLF and changing the byte count.
    assert output_text.encode("utf-8").decode("utf-8") == output_text
    os.makedirs("/output", exist_ok=True)
    with open(
        "/output/entry.txt", "w", encoding="utf-8", newline="\n"
    ) as output_file:
        output_file.write(output_text)


if __name__ == "__main__":
    main()
