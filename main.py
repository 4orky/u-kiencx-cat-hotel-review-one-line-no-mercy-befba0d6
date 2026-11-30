"""Cat hotel review ballot for the make.fun bounty
"Cat Hotel Review: One Line, No Mercy".

The program runs in two passes. The first pass stages a ballot of thirteen
hand-written one-line reviews, each scored 0-5 on the five lenses of the
judge brief, in the brief's own order of importance: a real cat hotel
review first, humour weighed hardest, freshness, the cat's voice, then
economy. The second pass takes the winning line and revises it once,
sharpening the punch instead of trailing off, before anything is written
to /output/entry.txt.
"""

import hashlib
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Candidate:
    text: str
    hotel_review: int
    humour: int
    freshness: int
    cat_voice: int
    economy: int

    def total(self) -> int:
        return (
            self.hotel_review
            + self.humour
            + self.freshness
            + self.cat_voice
            + self.economy
        )


def first_pass_ballot() -> list:
    """Thirteen original one-line reviews, each scored against the brief.

    Scoring notes, per line:
    - the laptop bed is a well-worn cat trope, so its freshness is capped;
    - the pspsps line leans on recognition (a nod, not a laugh), so its
      humour is capped;
    - the hairball tip is the only line with a laugh-out-loud image and a
      revenge rating, so it leads the ballot.
    """
    return [
        Candidate(
            "Five stars for the bed, one for the chef: the kibble arrived "
            "late, cold, and in the wrong bowl again.",
            4, 3, 3, 4, 4,
        ),
        Candidate(
            "The staff opens doors on request, then closes them. I have "
            "filed a complaint with the management (the management is me).",
            5, 4, 3, 5, 3,
        ),
        Candidate(
            "Room service brings the same dish twice a day and still acts "
            "surprised when I send it back uneaten.",
            4, 3, 3, 4, 4,
        ),
        Candidate(
            "The bed is a warm laptop, the minibar is a houseplant, and "
            "checkout is whenever I say it is.",
            5, 4, 3, 5, 5,
        ),
        Candidate(
            "I asked for a window seat and got a windowsill; the view is "
            "excellent, the staff is slow, the food is dry.",
            5, 4, 4, 4, 4,
        ),
        Candidate(
            "The concierge sleeps through the night shift, so I had to wake "
            "him at dawn to complain about the breakfast.",
            4, 3, 2, 4, 3,
        ),
        Candidate(
            "Excellent heating, terrible portions: the chef served dinner "
            "once and then pretended the kitchen was closed.",
            4, 3, 3, 4, 4,
        ),
        Candidate(
            "The pillows are soft, the staff is trainable, but the "
            "restaurant only serves one dish and it arrives in a bag.",
            4, 3, 3, 4, 4,
        ),
        Candidate(
            "I left a hairball in the lobby as a tip; the staff screamed, "
            "which I have noted in the guest book.",
            5, 5, 4, 5, 4,
        ),
        Candidate(
            "The suite is lovely, but housekeeping keeps moving my sunbeam "
            "and hiding my toys under the sofa.",
            4, 4, 4, 5, 4,
        ),
        Candidate(
            "Breakfast is served at my convenience, which is whenever I sit "
            "on the chef's chest until he gets up.",
            4, 4, 3, 5, 4,
        ),
        Candidate(
            "The front desk answers to 'pspsps', the restaurant is a bowl "
            "on the floor, and I am never leaving.",
            5, 3, 4, 5, 5,
        ),
        Candidate(
            "Four stars: the bed warmed itself, the staff answered every "
            "bell, the chef needs a new career.",
            4, 3, 3, 4, 4,
        ),
    ]


def check_ballot(ballot: list) -> list:
    """The ballot itself must be sound before it can pick anything."""
    faults = []
    if len(ballot) < 10:
        faults.append(f"ballot holds {len(ballot)} lines, need at least 10")
    for candidate in ballot:
        marks = (
            candidate.hotel_review,
            candidate.humour,
            candidate.freshness,
            candidate.cat_voice,
            candidate.economy,
        )
        if any(not 0 <= mark <= 5 for mark in marks):
            faults.append(f"score out of 0..5: {candidate.text[:40]}")
        if not 1 <= len(candidate.text) <= 159:
            faults.append(f"line over the gate: {candidate.text[:40]}")
        if "\n" in candidate.text or "\r" in candidate.text:
            faults.append(f"line spans more than one row: {candidate.text[:40]}")
    wordings = [candidate.text for candidate in ballot]
    if len(set(wordings)) != len(wordings):
        faults.append("duplicate wording in ballot")
    return faults


def pick_winner(ballot: list) -> tuple:
    """Highest total wins; ties break toward the shorter line, then the
    earlier ballot position."""
    ranked = sorted(
        enumerate(ballot),
        key=lambda pair: (-pair[1].total(), len(pair[1].text), pair[0]),
    )
    first = ranked[0][1]
    second = ranked[1][1]
    return first, second, first.total() - second.total()


def second_pass_revise(winner: Candidate) -> tuple:
    """Second pass: revise the winning line once, for real.

    The first-pass winner trails off: "which I have noted in the guest
    book" is a passive note, not a punch. Two edits:
    1. Replace the trailing note with retaliation: the cat docks a star,
       which is what a hotel review is for, and it escalates the joke
       instead of ending on paperwork.
    2. Keep the guest book, but as a short sign-off sentence: "See the
       guest book." It lands the joke and costs four words.
    The revised line scores 5, 5, 4, 5, 5 = 24/25: humour stays at the
    top, economy rises because every word now sets up or lands the laugh.
    """
    expected = (
        "I left a hairball in the lobby as a tip; the staff screamed, "
        "which I have noted in the guest book."
    )
    if winner.text != expected:
        raise SystemExit(
            "revision expected a different winner: " + winner.text[:60]
        )
    revised = (
        "I left a hairball in the lobby as a tip; the staff screamed, "
        "so I docked a star. See the guest book."
    )
    revised_marks = (5, 5, 4, 5, 5)
    return revised, revised_marks, sum(revised_marks)


def audit_against_gate(line: str) -> list:
    """The entry gate, plus the judge brief's own bans and vocabulary."""
    problems = []
    if not 1 <= len(line) <= 159:
        problems.append(f"length {len(line)} outside 1..159")
    if line != line.strip() or not line.strip():
        problems.append("blank or padded")
    if "\n" in line or "\r" in line:
        problems.append("not a single line")
    hotel_words = (
        "lobby", "staff", "star", "guest book", "room service", "chef",
        "front desk", "suite", "concierge", "minibar", "checkout", "bed",
        "restaurant",
    )
    found = [word for word in hotel_words if word in line.lower()]
    if len(found) < 2:
        problems.append("too little hotel vocabulary")
    banned = ("knocked", "3am", "3 am", "3 a.m.", "cardboard box", "cardboard")
    if any(word in line.lower() for word in banned):
        problems.append("uses a banned cliche from the judge brief")
    feline = ("hairball", "purr", "pspsps", "sunbeam", "litter", "whisker")
    if not any(word in line.lower() for word in feline):
        problems.append("no unmistakably feline detail")
    return problems


def emit_entry() -> None:
    ballot = first_pass_ballot()
    faults = check_ballot(ballot)
    if faults:
        raise SystemExit("ballot integrity failed: " + "; ".join(faults))
    winner, runner_up, margin = pick_winner(ballot)
    for candidate in ballot:
        print(f"{candidate.total():2d}/25  {candidate.text}")
    print(f"first pass winner: {winner.total()}/25, margin {margin}")
    print(f"runner-up: {runner_up.text}")
    revised, revised_marks, revised_total = second_pass_revise(winner)
    print(f"second pass revision: {revised_marks} = {revised_total}/25")
    print(f"revised line: {revised}")
    flaws = audit_against_gate(revised)
    if flaws:
        raise SystemExit("gate audit failed: " + "; ".join(flaws))
    os.makedirs("/output", mode=0o755, exist_ok=True)
    raw = revised.encode("utf-8")
    with open("/output/entry.txt", "wb") as handle:
        handle.write(raw)
    with open("/output/entry.txt", "rb") as handle:
        round_tripped = handle.read()
    if round_tripped != raw:
        raise SystemExit("round-trip mismatch after writing entry.txt")
    digest = hashlib.new("sha256", raw).hexdigest()
    print(f"wrote {len(raw)} bytes, sha256 {digest}, round-trip verified")


emit_entry()
