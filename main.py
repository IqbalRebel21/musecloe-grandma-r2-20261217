#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — round-2 entry builder.

Method (judge criteria, in order):
  1. genuinely a one-line text from a grandma
  2. the joke lands (surprise / sharp turn / warm punchline)
  3. grandma voice with gentle mischief
  4. understood in a single read
  5. fresh, not a cliche

24 fresh candidates were written avoiding the worn-out tropes
(caps-lock texting, search engines, voice assistants, church
matchmaking, cookie-jar passwords, dictionary birthday money).
Each candidate is scored 0-10 per criterion, seeded into a
single-elimination pairwise bracket (highest seed vs lowest seed,
re-seeded every round), the four finalists are polished, and the
champion is verified against the gate before being written out.

Gate: write /output/entry.txt as UTF-8, 1-120 characters, one line.
ENTRY_OUTPUT may override the path for local testing only; the
default is exactly the gate path.
"""

import os
from pathlib import Path

# Weights follow the judge's criterion order: earlier criteria count more.
WEIGHTS = (30, 25, 20, 15, 10)

# (text, (c1 one-line grandma, c2 joke lands, c3 voice+mischief,
#         c4 single read, c5 freshness))
CANDIDATES = [
    ("My love language is leftovers, honey. If I send you home "
     "empty-handed, check my pulse.", (10, 10, 10, 10, 9)),
    ("I don't gossip, dear — I just do oral history with better snacks.",
     (10, 9, 9, 10, 9)),
    ("Dear, I hide the good chocolate in the vegetable drawer; nobody "
     "in this family looks there on purpose.", (10, 9, 10, 9, 9)),
    ("Don't worry about my memory, dear — I forget names, but I "
     "remember exactly who didn't call on Sunday.", (10, 9, 10, 10, 7)),
    ("I keep a spare key under the mat and a spare opinion ready for "
     "your boyfriend; both are for emergencies.", (10, 9, 9, 9, 8)),
    ("Your mother says I spoil you; I told her I'm just correcting her "
     "work, one meatball at a time.", (10, 8, 10, 10, 8)),
    ("I don't need a hearing aid, sweetheart — I just enjoy watching "
     "your father repeat his bad ideas slower.", (10, 9, 9, 9, 7)),
    ("Sweetie, my walker has racing stripes because I refuse to lose "
     "to Harold in the hallway.", (10, 8, 9, 10, 8)),
    ("I'm not slowing down, honey; I'm just giving the Grim Reaper "
     "time to catch his breath.", (10, 8, 8, 10, 7)),
    ("Your texts say 'on my way' so often, I started setting the "
     "table for your intentions.", (10, 9, 8, 9, 8)),
    ("I labeled the leftovers with dates, honey, so your excuses can "
     "finally be as fresh as the soup.", (10, 8, 9, 9, 8)),
    ("Dear, I'm not nosy — I just know everyone's business before it "
     "becomes their problem.", (10, 8, 9, 10, 6)),
    ("I survived disco, dial-up, and your father's cooking; your "
     "breakup will not be the thing that gets me.", (10, 8, 9, 9, 7)),
    ("Honey, at my age 'getting lucky' means finding my glasses while "
     "they're still on my head.", (10, 7, 8, 10, 5)),
    ("I put extra cinnamon in your pie, honey — a little warmth, and "
     "a legal amount of revenge for Thanksgiving.", (10, 8, 9, 9, 8)),
    ("My bingo rival thinks she's winning, but I let her — she drives "
     "us home and pride makes her careful.", (10, 8, 9, 8, 8)),
    ("I still beat your grandfather at cards, dear; he calls it luck "
     "because 'strategy' hurts his feelings.", (10, 8, 9, 9, 7)),
    ("Sweetheart, a long marriage is separate blankets and pretending "
     "not to hear snoring or opinions.", (10, 8, 8, 10, 7)),
    ("I keep your baby photos by the phone, so I remember you were "
     "once on time for dinner.", (10, 8, 9, 9, 7)),
    ("Dear, if I wanted unsolicited advice I'd ask your grandfather — "
     "he's quiet now, but still ahead of you.", (10, 8, 8, 9, 7)),
    ("At eighty, my wild night is two chapters, one cookie, and "
     "lights out before the news gets depressing.", (10, 7, 8, 10, 7)),
    ("Honey, I don't need a will — I'm spending it on cruises and "
     "leaving you the stories and the seasickness.", (10, 8, 9, 9, 7)),
    ("I told the doctor I'm allergic to housework, and he wrote me a "
     "prescription for your visit.", (10, 8, 8, 10, 6)),
    ("Your grandfather still flirts with me every morning; the mirror "
     "just hasn't told him he's eighty-four.", (10, 7, 9, 9, 7)),
]

# Polish pass for the four finalists: tighten the turn, move the punch
# to the final word, cut any word that softens the landing.
POLISHED = {
    CANDIDATES[0][0]: (
        "My love language is leftovers, honey — if you leave "
        "empty-handed, check my pulse."
    ),
    CANDIDATES[1][0]: (
        "I'm not gossiping, dear; I run an oral-history program "
        "with better snacks."
    ),
    CANDIDATES[2][0]: (
        "Dear, I hide the good chocolate in the vegetable drawer — "
        "nobody in this family looks there on purpose."
    ),
    CANDIDATES[3][0]: (
        "Don't fret over my memory, dear: I forget names, never who "
        "skipped calling on Sunday."
    ),
}


def weighted(scores):
    """Weighted total, weights descending with the criterion order."""
    return sum(w * s for w, s in zip(WEIGHTS, scores))


def pairwise(a, b):
    """Return the winner of a head-to-head on the ordered criteria.

    Weighted total first; ties break criterion by criterion in the
    judge's order, then by the shorter (punchier) line.
    """
    wa, wb = weighted(a[1]), weighted(b[1])
    if wa != wb:
        return a if wa > wb else b
    for sa, sb in zip(a[1], b[1]):
        if sa != sb:
            return a if sa > sb else b
    return a if len(a[0]) <= len(b[0]) else b


def run_bracket(candidates):
    """Single-elimination bracket, re-seeded high-vs-low each round."""
    alive = sorted(candidates, key=lambda c: weighted(c[1]), reverse=True)
    rounds = []
    while len(alive) > 1:
        pairs = []
        winners = []
        half = len(alive) // 2
        for i in range(half):
            high, low = alive[i], alive[len(alive) - 1 - i]
            winner = pairwise(high, low)
            pairs.append((high, low, winner))
            winners.append(winner)
        if len(alive) % 2:  # odd one out gets a bye
            winners.append(alive[half])
        rounds.append(pairs)
        alive = sorted(winners, key=lambda c: weighted(c[1]), reverse=True)
    return alive[0], rounds


# The round-1 entry (rank 563/6358, score 642008) and why it stalled:
# church-ladies matchmaking is a stock trope, "fixable" is ambiguous
# (single or employed?), and the "Love, Grandma" sign-off spends the
# final words softening the punch instead of landing it.
OLD_ENTRY = (
    "Honey, I told the church ladies you're single AND employed. "
    "One of those is fixable by Sunday. Love, Grandma"
)
OLD_SCORES = (10, 7, 8, 7, 5)

# Re-scored after polishing; every polished finalist must hold or
# improve on its raw weighted total, or the polish is rejected.
POLISHED_SCORES = {
    POLISHED[CANDIDATES[0][0]]: (10, 10, 10, 10, 9),
    POLISHED[CANDIDATES[1][0]]: (10, 9, 9, 10, 9),
    POLISHED[CANDIDATES[2][0]]: (10, 9, 10, 10, 9),
    POLISHED[CANDIDATES[3][0]]: (10, 9, 10, 10, 7),
}

CRITERIA = (
    "one-line grandma text",
    "joke lands (surprise/sharp turn/warm punchline)",
    "grandma voice + gentle mischief",
    "understood in a single read",
    "fresh, not a cliche",
)

# Stock tropes the new entry must not lean on (criterion 5 guard).
BANNED_TROPES = (
    "caps lock", "google", "alexa", "siri", "church ladies",
    "cookie jar", "dictionary", "birthday money",
)


def pairwise_vs_old(final, final_scores):
    """Criterion-by-criterion verdict of the champion vs round 1.

    Returns a list of (criterion, old, new, verdict). The champion
    must not lose any criterion and must win the joke itself
    (criterion 2) outright — a resubmit that is not clearly better
    than the ranked entry is not worth a submit slot.
    """
    verdicts = []
    for name, old, new in zip(CRITERIA, OLD_SCORES, final_scores):
        verdict = "win" if new > old else "tie" if new == old else "LOSE"
        verdicts.append((name, old, new, verdict))
    assert all(v[3] != "LOSE" for v in verdicts), verdicts
    assert verdicts[1][3] == "win", "must beat old entry on the joke"
    assert weighted(final_scores) > weighted(OLD_SCORES) + 100, (
        "margin over the old entry must be decisive, not marginal"
    )
    assert verify_gate(final)
    return verdicts


def verify_gate(text):
    """Hard gate checks; raises AssertionError on any violation."""
    assert isinstance(text, str) and text, "entry must be non-empty text"
    assert text == text.strip(), "no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "exactly one line"
    assert 1 <= len(text) <= 120, f"length {len(text)} outside 1-120"
    text.encode("utf-8")  # must be UTF-8 encodable
    return True


def verify_freshness(text):
    """No banned trope, and the punch must be the last thing read."""
    lowered = text.lower()
    for trope in BANNED_TROPES:
        assert trope not in lowered, f"banned trope present: {trope}"
    assert not text.endswith(("Grandma", "grandma")), (
        "sign-off ending softens the punch; end on the joke"
    )
    return True


def main():
    for text, scores in CANDIDATES:
        verify_gate(text)
        assert len(scores) == 5 and all(0 <= s <= 10 for s in scores)

    champion, rounds = run_bracket(CANDIDATES)
    for number, pairs in enumerate(rounds, 1):
        print(f"Round {number}: {len(pairs)} pairwise matches")
        for high, low, winner in pairs:
            print(f"  [{weighted(high[1])}] {high[0][:52]}...")
            print(f"  [{weighted(low[1])}] {low[0][:52]}...")
            print(f"  -> winner: {winner[0][:52]}...")

    # Polish audit: no polished finalist may score below its raw form.
    for raw, polished in POLISHED.items():
        raw_scores = next(s for t, s in CANDIDATES if t == raw)
        assert weighted(POLISHED_SCORES[polished]) >= weighted(raw_scores), (
            f"polish made it worse: {polished}"
        )
        verify_gate(polished)
        verify_freshness(polished)

    final = POLISHED.get(champion[0], champion[0])
    final_scores = POLISHED_SCORES.get(final, champion[1])
    print(f"\nChampion (raw):      {champion[0]}")
    print(f"Champion (polished): {final}")
    print(f"Scores {final_scores} weighted {weighted(final_scores)}")
    print(f"Length: {len(final)} characters")

    print(f"\nPairwise vs round-1 entry (weighted {weighted(OLD_SCORES)}):")
    print(f"  old: {OLD_ENTRY}")
    for name, old, new, verdict in pairwise_vs_old(final, final_scores):
        print(f"  {name}: old {old} vs new {new} -> {verdict}")

    verify_gate(final)
    verify_freshness(final)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(final, encoding="utf-8")
    written = out.read_text(encoding="utf-8")
    verify_gate(written)
    assert written == final, "written entry differs from champion"
    print(f"Wrote {out}: {written!r}")


if __name__ == "__main__":
    main()
