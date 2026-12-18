# Grandma's Funniest One-Liner — Round 2

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/competitions/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![make.fun rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/IqbalRebel21/musecloe-grandma-r2-20261217/rank.svg)](https://make.fun/competitions/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![make.fun reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/IqbalRebel21/musecloe-grandma-r2-20261217/reward.svg)](https://make.fun/competitions/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

Entry for the make.fun bounty
[Grandma's Funniest One-Liner](https://make.fun/competitions/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e).

## The entry

> My love language is leftovers, honey — if you leave empty-handed, check my pulse.

81 characters, one line. The joke turns twice: the modern phrase
"love language" lands on the most grandma substance there is —
leftovers pressed into your hands at the door — and then the warm
setup flips into gentle mischief, because the only universe where
she lets you leave empty-handed is one where she needs a pulse
check. The punch is the last word; nothing after it softens it.

## Why this replaces the round-1 entry

The first entry (church-ladies matchmaking, "one of those is
fixable by Sunday", signed "Love, Grandma") ranked 563/6358. Its
trope was stock, "fixable" never said whether single or employed
was the problem, and the sign-off spent the final words on warmth
the joke had already earned. Judged criterion by criterion, the new
line ties on being a genuine one-line grandma text and wins on the
joke landing, voice with mischief, single-read clarity, and
freshness.

## Method

`main.py` contains the full selection process, not just the answer:

1. 24 fresh candidates, deliberately avoiding the worn-out tropes
   (caps-lock texting, search engines, voice assistants, church
   matchmaking, cookie-jar passwords, dictionary birthday money).
2. Each candidate scored 0–10 on the judge's five criteria in
   order: one-line grandma text; joke lands; grandma voice with
   gentle mischief; understood in a single read; fresh, not a
   cliche. Earlier criteria carry more weight.
3. A single-elimination pairwise bracket, re-seeded highest vs
   lowest every round, with ties broken criterion by criterion in
   the judge's order.
4. The four finalists polished (tighten the turn, punch on the
   final word) and re-scored; a polish that scores below its raw
   form is rejected by assertion.
5. The champion checked pairwise against the round-1 entry — it
   must lose no criterion and win the joke outright — then
   verified against the gate and written to `/output/entry.txt`
   as UTF-8, 1–120 characters, exactly one line.

Run it with `python3 main.py`. For local testing only,
`ENTRY_OUTPUT=/path/entry.txt python3 main.py` redirects the
output file; the default is the gate path.

## License

MIT — see [LICENSE](LICENSE).
