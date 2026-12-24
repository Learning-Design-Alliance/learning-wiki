"""
questions.py — the site's "Common questions" pages, from questions/*.md.

A teacher, trainer or parent arrives with a question ("How far apart should I space practice?"), not with the name
of a principle. Each page in questions/ answers one in plain words and links every statement to the claim or
principle it rests on. They are a way in, not a kind of evidence: no `type:`, no entry in wiki-index.json, and
nothing may cite one. `scripts/check_questions.py` (in lint) keeps their form and their links right.

The pages are copied as written, with the index grouped by the `group:` field.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from check_questions import GROUPS, load  # noqa: E402 - mkdocs restores sys.path once a hook has loaded


def index_markdown(pages: list) -> str:
    lines = ["# Common questions", "",
             "Short answers in plain words, each linked to the research behind it. They were written by AI from this "
             "wiki's own pages and no person has checked them yet, so follow the links before you rely on one.", ""]
    for g in GROUPS:
        rows = [p for p in pages if p["group"] == g]
        if rows:
            lines += [f"## {g}", ""] + [f"* [{p['title']}]({p['slug']}.md)" for p in rows] + [""]
    return "\n".join(lines) + "\n"


def on_files(files, config):
    pages = load()
    if not pages:
        return files
    from mkdocs.structure.files import File
    files.append(File.generated(config, "questions/index.md", content=index_markdown(pages)))
    for p in pages:
        files.append(File.generated(config, f"questions/{p['slug']}.md", content=p["text"]))
    return files
