"""simulator_line_lib.py — the one labelled line in which a page may say what LearnerSim predicts.

The maintainer decided (2026-12-23, "Yes, allow the labeled simulator line on wiki pages") that an
existing page of design guidance may carry one line saying what the learning-graph simulator predicts,
whether or not it agrees with the page. The wiki stays the one source of design guidance; the simulator
publishes none of its own. A pattern the simulator finds that has no page is still written as a
hypothesis page (scripts/hypothesis_lib.py).

A model's prediction beside research is easily read as one more study, so the line has one exact form,
and lint fails anything else:

    > **Simulator prediction** · agrees with this page · LearnerSim [X.Y.Z](<tag URL>) predicts that
    > <prediction>, in NN% of its plausible settings. A model's prediction, not evidence: ...

written on ONE line (wrapped here only to fit). `line()` writes it and `problems()` checks it.

- `agrees with this page` or `disagrees with this page`: a disagreement is written, never left out.
- the version is a tagged release, linked to its tag. Only a release whose research release is public
  may be quoted. Lint cannot see that; the person or agent adding the line checks it.
- NN% is the share of the simulator's plausible settings that give the stated prediction, as printed in
  that release. A prediction read at the default settings alone has no share, so it gets no line.
- the prediction cites nothing and gives no size: no link, claim marker, DOI, evidence code or effect
  size. That is what keeps every tool that reads those from counting it.

It is a paragraph of its own, at most one a page, only in the folders below, and never in the banner
block or in a section that holds evidence (`EVIDENCE_SECTIONS`). scripts/test_simulator_line.py runs the
evidence tools with and without the line and fails if any output differs.

A tool that hands a page's text to a model to read its evidence passes it through `strip()` first
(contract_view.py, draft_contracts.py and find_page_syntheses.py do).
"""
from __future__ import annotations

import re

import hypothesis_lib

FOLDERS = ("principles", "patterns", "elements", "strategies")
STANCES = ("agrees with this page", "disagrees with this page")
LABEL = "> **Simulator prediction** ·"
TAG_URL = "https://github.com/Learning-Design-Alliance/LearnerSim/tree/v"
ENDING = "A model's prediction, not evidence: it changes no marker or rating on this page."

LINE_RE = re.compile(
    r"^" + re.escape(LABEL) + r" (?P<stance>" + "|".join(STANCES) + r") · "
    r"LearnerSim \[(?P<version>\d+\.\d+\.\d+)\]\(" + re.escape(TAG_URL) + r"(?P<tag>\d+\.\d+\.\d+)\) "
    r"predicts that (?P<prediction>\S.*\S), in (?P<share>\d{1,3})% of its plausible settings\. "
    + re.escape(ENDING) + r"$")

# Any line that names the simulator (or its repository's former name), or carries a label like this one, is held to
# the form. "Simulator" alone is an ordinary word on these pages (driving, nursing, surgery).
MENTION_RE = re.compile(r"LearnerSim|Learning-Design-Alliance/learning-simulator|\*\*\s*simulat\w+\s+predict\w*", re.I)
EVIDENCE_SECTIONS = re.compile(
    r"claims|evidence|key sources|fitting the design to a situation|theory|supporting|contradicting", re.I)

_COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
_NOT_ALLOWED = (
    (re.compile(r"\]\(|https?://|\bdoi\b|\b10\.\d{4,}/", re.I), "a link or DOI"),
    (re.compile(r"\[(?:[+~\-–][SMW]?|X)\]"), "a claim marker"),
    (re.compile(r"`"), "code marks (an evidence code or a situation tag)"),
    (re.compile(r"[=%<>]|\d\.\d|\.\d|\b(?:SDs?|SMD|standard deviations?|effect size|Cohen|Hedges)\b"),
     "a size or statistic; state the direction only"),
)


def line(stance: str, version: str, prediction: str, share: int) -> str:
    """The line in its one form. Raises ValueError rather than write one lint would refuse."""
    out = (f"{LABEL} {stance} · LearnerSim [{version}]({TAG_URL}{version}) predicts that {prediction}, "
           f"in {share}% of its plausible settings. {ENDING}")
    bad = _line_problems(out)
    if bad:
        raise ValueError("; ".join(bad))
    return out


def _line_problems(text: str) -> list[str]:
    m = LINE_RE.match(text)
    if not m:
        return ["names the simulator outside the one allowed form (see scripts/simulator_line_lib.py): "
                + text.strip()[:90]]
    out = []
    if m["version"] != m["tag"]:
        out.append(f"the version {m['version']} links to tag v{m['tag']}")
    if int(m["share"]) > 100:
        out.append(f"the share {m['share']}% is over 100%")
    for pattern, what in _NOT_ALLOWED:
        if pattern.search(m["prediction"]):
            out.append(f"the prediction holds {what}")
    return out


def problems(text: str, folder: str) -> list[str]:
    """What is wrong with how a page mentions the simulator. Empty for a page that does not, and for a
    hypothesis page, whose own flag and banner say what it is."""
    fm = hypothesis_lib.frontmatter_text(text)
    if hypothesis_lib.is_hypothesis(text):
        return (["a hypothesis page is already a simulator prediction; it carries no simulator line"]
                if LABEL in text else [])
    if folder not in FOLDERS:
        # Research releases about the simulator are cited as sources elsewhere; only the label is refused.
        return [f"a simulator line is not allowed in {folder}/"] if LABEL in text else []
    out = []
    if MENTION_RE.search(fm):
        out.append("the frontmatter names the simulator; the line belongs in the body only")
    body = text[text.index(fm) + len(fm) + len("\n---"):] if fm else text
    # A comment is not on the page. Blank it but keep its line count, so what is around the line is still seen.
    lines = _COMMENT_RE.sub(lambda m: "\n" * m.group(0).count("\n"), body).split("\n")
    section, subsection, found, fenced = None, None, 0, False
    for i, ln in enumerate(lines):
        if ln.lstrip().startswith("```"):
            fenced = not fenced
        heading = None if fenced else re.match(r"^(#{2,3}) (.+?)\s*$", ln)
        if heading:
            if len(heading[1]) == 2:
                section, subsection = heading[2], None
            else:
                subsection = heading[2]
        if not MENTION_RE.search(ln):
            continue
        bad = _line_problems(ln)
        out += bad
        if bad and not LINE_RE.match(ln):
            continue
        found += 1
        if fenced:
            out.append("the line is inside a code block")
        if section is None:
            out.append("the line is above the first section, beside the page's evidence summary")
        for name in (section, subsection):
            if name and EVIDENCE_SECTIONS.search(name):
                out.append(f"the line is in {name!r}, a section that holds evidence")
        around = [lines[j].strip() for j in (i - 1, i + 1) if 0 <= j < len(lines)]
        if any(around):
            out.append("the line is not a paragraph of its own (a blank line before and after)")
    if found > 1:
        out.append(f"{found} simulator lines; a page carries at most one")
    return out


def strip(text: str) -> str:
    """The page without its simulator line, for a tool that judges or quotes a page's evidence."""
    return "\n".join(ln for ln in text.split("\n") if not ln.lstrip().startswith(LABEL))
