# "Compared with" sections

A design page's `## Compared with` section shows, study by study, which of two designs did better, for whom, by how much and when it was tested. The first is on
[`patterns/worked-examples.md`](../../patterns/worked-examples.md) (PR 751, approved by the maintainer 2026-12-24); copy its form. `python3 eval/compared-with/pick.py <kind/slug> <out dir>` lists a page's
causal studies with full text on hand and writes each text out.

One agent writes a page's section (this file), and another who has not seen it checks it (`CHECK.md`). At most two agents at a time.

## Writing the section

1. **Choose 7 to 10 studies**, read in full. Each compares the page's design directly with another design a teacher might use instead, on an objective test. Cover the choices a designer faces (against what? which order? how much
   support? how long until the test?). Take the studies that found nothing or the opposite as readily as those that found a gain: choose on design, size, real classrooms and a delayed test, never on the result. Prefer `r3` and `r2`, more than one country and
   age group. Leave out single-group before-and-after studies and ratings.
2. **Each row**: the two designs, the first named in bold; the study linked to the claim page that carries this result, with the page's `[+~-][SMW]` marker (never stronger than the claim allows; `+` when the result supports the page's design); who was
   taught, age, country, when tested; then the winner in bold (**No clear difference.** when the test was not significant), the two scores in the order the designs are named, and the effect size the paper prints, or without one its p value.
   Only printed numbers: never compute, convert or read a figure.
3. **Headings** name the thing compared with (`### Against rereading`). Three to five of them, plain words.
4. **The opening paragraph** (3 or 4 sentences) says in plain words what these studies show together and what they do not settle. No counting of votes, no average. The second paragraph is the standing note on the Worked Examples page, adapted.
5. **Every row's result is on a claim page.** If no claim carries it, write one (template in `CLAUDE.md`, `status: review`, DOI checked on Crossref for title and first author). **Every study has a record** in `observations/` (`observations/SCHEMA.md`; validate with
   `scripts/check_observations.py`). Do not write a second record of a study that has one: check its DOI first.
6. If a row contradicts what the page says elsewhere (its situation table, its default design), change the page's words by the least that makes them true, and say so in the reply.
7. The section goes straight after the page's opening description.

Errors in a paper (a p that does not fit its statistic) are recorded as printed and noted on the claim, not in the table.
