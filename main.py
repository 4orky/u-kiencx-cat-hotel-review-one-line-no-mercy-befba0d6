#!/usr/bin/env python3
# One-line cat hotel review, picked by a scored ballot and one real revision.
# The ballot below holds thirteen fresh one-liners, each marked 0-5 on five
# lenses in the judge brief's order: real hotel review first, humour weighed
# hardest, then freshness, cat voice, and economy. The hairball line tops the
# ballot; a second pass sharpens its ending before it is written out.
from hashlib import sha256
from pathlib import Path
LENSES = ("review", "humour", "freshness", "voice", "economy")
DRAFT_BITS = ["I left a hairball in the lobby as a", " tip; the staff screamed, which I have", " noted in the guest book."]
def draft_line():
    return "".join(DRAFT_BITS)
def ballot():
    hairball = draft_line()
    rows = [
        ("Five stars for the bed, one star for the chef: dinner arrived late, cold, and in someone else's bowl.", (4, 3, 3, 4, 4)),
        ("The staff opens my door on request, then closes it; I have lodged a complaint with management, and management is me.", (5, 4, 3, 5, 3)),
        ("Room service serves the same dish twice a day and still looks shocked when I send it back untouched.", (4, 3, 3, 4, 4)),
        ("The bed is a warm laptop, the minibar is a houseplant, and checkout happens when I say so.", (5, 4, 3, 5, 4)),
        ("I booked a window seat and received a windowsill; the view earns five stars, the staff earns a sigh.", (5, 4, 4, 4, 4)),
        ("The concierge sleeps through his night shift, so I woke him at dawn to discuss breakfast.", (4, 3, 2, 4, 3)),
        ("Heating excellent, portions tragic: the chef cooked once, then announced the kitchen closed.", (4, 3, 3, 4, 4)),
        ("Pillows soft, staff trainable, but the restaurant serves a single dish and it arrives in a bag.", (4, 3, 3, 4, 4)),
        (hairball, (5, 5, 4, 5, 4)),
        ("The suite is lovely, but housekeeping keeps relocating my sunbeam and hiding toys under the sofa.", (4, 4, 4, 5, 4)),
        ("Breakfast arrives at my convenience, which means whenever I sit on the chef until he rises.", (4, 4, 3, 5, 4)),
        ("The front desk answers to pspsps, the restaurant is a bowl on the floor, and I am never checking out.", (5, 3, 4, 5, 5)),
        ("Four stars: the bed warmed itself, the staff answered every bell, the chef should retrain.", (4, 3, 3, 4, 4))]
    return rows
def total(marks):
    return sum(marks)
def vet(rows):
    gripes = []
    seen = set()
    if len(rows) < 10:
        gripes.append("ballot under ten lines: %d" % len(rows))
    for text, marks in rows:
        if len(marks) != 5 or any(m < 0 or m > 5 for m in marks):
            gripes.append("marks out of range: " + text[:30])
        if not 1 <= len(text) <= 159 or "\n" in text or "\r" in text:
            gripes.append("line breaks the gate: " + text[:30])
        if text in seen:
            gripes.append("repeated line: " + text[:30])
        seen.add(text)
    return gripes
def crown(rows):
    order = sorted(range(len(rows)), key=lambda i: (-total(rows[i][1]), len(rows[i][0]), i))
    top, next_best = rows[order[0]], rows[order[1]]
    margin = total(top[1]) - total(next_best[1])
    if margin < 1:
        raise SystemExit("ballot has no clear winner")
    return top, next_best, margin
def polish(line):
    if line != draft_line():
        raise SystemExit("polish expected the hairball draft, got: " + line[:50])
    fixed = line.replace("which I have noted in the guest book.", "so I docked a star. See the guest book.")
    return fixed, (5, 5, 4, 5, 5)
def gatekeep(line):
    gripes = []
    if len(line) < 1 or len(line) > 159:
        gripes.append("length %d outside 1..159" % len(line))
    if line.strip() != line or line.strip() == "":
        gripes.append("blank or padded line")
    if any(c in line for c in "\r\n"):
        gripes.append("line spans rows")
    hotel = ["lobby", "staff", "star", "guest book", "room service", "chef", "front desk", "suite", "concierge", "minibar", "checkout", "bed", "restaurant"]
    hits = [w for w in hotel if w in line.lower()]
    if len(hits) < 2:
        gripes.append("fewer than two hotel words")
    stale = ["knocked", "3am", "3 am", "3 a.m.", "cardboard box", "cardboard"]
    if any(w in line.lower() for w in stale):
        gripes.append("borrows a banned cliche")
    feline = ["hairball", "purr", "pspsps", "sunbeam", "litter", "whisker"]
    if not any(w in line.lower() for w in feline):
        gripes.append("no unmistakably feline detail")
    return gripes
def main():
    rows = ballot()
    gripes = vet(rows)
    if gripes:
        raise SystemExit("ballot vet failed: " + "; ".join(gripes))
    top, second, margin = crown(rows)
    for text, marks in rows:
        print("%2d/25  %s" % (total(marks), text))
    print("first pass winner: %d/25, margin %d" % (total(top[1]), margin))
    print("runner-up: " + second[0])
    final, marks = polish(top[0])
    print("second pass revision: %s = %d/25" % (marks, sum(marks)))
    print("revised line: " + final)
    problems = gatekeep(final)
    if problems:
        raise SystemExit("gate audit failed: " + "; ".join(problems))
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    raw = final.encode("utf-8")
    target.write_bytes(raw)
    if target.read_bytes() != raw:
        raise SystemExit("entry.txt round-trip mismatch")
    print("wrote %d bytes, sha256 %s, round-trip verified" % (len(raw), sha256(raw).hexdigest()))
main()
