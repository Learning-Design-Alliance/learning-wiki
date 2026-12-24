#!/usr/bin/env python3
"""
build_longtail.py — render the wiki's long tail into a built mkdocs site.

mkdocs renders the curated tier only (docs_hooks/two_tier.py says which pages are
which and why). This renders the rest, claims, strategies and the elements and
theories not marked canonical, at the URLs mkdocs would have given them
(`site/claims/<slug>/index.html`), with the same markdown extensions and the same
metadata panel (docs_hooks/page_metadata.py), but a light page: Material's
stylesheet and a one-line header instead of the full theme and its navigation,
which was most of every page's weight. It also writes each long-tail folder's
letter pages (`site/claims/all/a/`), which the folder's landing page links.

Run after `mkdocs build`, before Pagefind:

    python3 scripts/build_longtail.py [--site site] [--workers 8]

With --compress, run after Pagefind instead (build_site.sh does, under COMPRESS_LONGTAIL=1): it
swaps each long-tail page for a stub filled from gzipped shards in the browser (see compress()).
"""
import argparse
import html
import json
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "docs_hooks"))
sys.path.insert(0, str(ROOT / "scripts"))
import two_tier  # noqa: E402
import lda_bar  # noqa: E402

EXTENSIONS = ["admonition", "attr_list", "md_in_html", "footnotes", "pymdownx.details",
              "pymdownx.superfences", "pymdownx.highlight", "pymdownx.tasklist", "tables", "toc"]
EXT_CONFIG = {"pymdownx.tasklist": {"custom_checkbox": True}, "toc": {"permalink": True}}

# The light pages carry mkdocs-material's palette CSS but not its JavaScript, so the body attribute
# alone fixed every one to the light scheme: a reader in dark mode went light on opening the
# strategies A-Z (maintainer, 2026-10-15). The script reads the choice Material saved, under the
# same key (the site root's path + ".__palette"), before the page paints.
TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} - Learning Design Wiki</title>
<link rel="icon" href="{rel}branding/lda-monogram-dawn.svg" type="image/svg+xml">
{css}
</head>
<body dir="ltr" data-md-color-scheme="default" data-md-color-primary="custom" data-md-color-accent="custom">
<script src="{rel}assets/javascripts/lt-palette.js?v=@V@" data-root="{rel}"></script>
<main class="lt-main"><article class="md-typeset"{pagefind}>
{body}
</article></main>
<footer class="lt-footer">{footer}</footer>
<script src="{rel}assets/javascripts/lt-nav.js?v=@V@" data-root="{rel}" data-folder="{folder}"></script>
</body>
</html>
"""

_state = {}


def _init(site: str, css_paths: list, owned: set) -> None:
    import markdown
    import yaml
    import page_metadata
    page_metadata.LEGEND_URL = "../evidence-codes/"
    page_metadata.COMPACT = True
    # The footer line is mkdocs.yml's `copyright`, so the two tiers carry the same one.
    footer = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8")).get("copyright", "")
    _state.update(site=Path(site), css=css_paths, owned=owned, yaml=yaml, pm=page_metadata, footer=footer,
                  md=markdown.Markdown(extensions=EXTENSIONS, extension_configs=EXT_CONFIG))


def _css(rel: str) -> str:
    return "\n".join(f'<link rel="stylesheet" href="{rel}{c}">' for c in _state["css"])


def _write(url: str, title: str, folder: str, body_html: str, index: bool, kind: str = "") -> None:
    rel = "../" * url.rstrip("/").count("/") + "../" if url else ""
    out = _state["site"] / url / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEMPLATE.replace("@V@", two_tier.VERSION).format(title=html.escape(title), rel=rel, css=_css(rel), folder=folder,
                                   body=body_html,
                                   pagefind=two_tier.pagefind_attrs(kind) if index else "",
                                   footer=_state["footer"]), encoding="utf-8")


class _Page:
    def __init__(self, src, meta):
        self.file = type("F", (), {"src_path": src, "src_uri": src})()
        self.meta = meta


def render_page(key: str) -> None:
    from urllib.parse import unquote
    folder, slug = key.split("/", 1)
    text = (ROOT / f"{key}.md").read_text(encoding="utf-8")
    meta, body = {}, text
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end > 0:
            try:
                meta = _state["yaml"].safe_load(text[4:end]) or {}
            except Exception:
                meta = {}
            body = text[end + 4:].lstrip("\n")
    src = f"{key}.md"
    url = unquote(two_tier.dir_url(src))
    body = _state["pm"].on_page_markdown(body, _Page(src, meta), None, None)
    # Every .md link becomes a directory URL: the long tail's own pages and the
    # curated pages mkdocs wrote are both at folder/slug/.
    body = two_tier.rewrite_links(body, src, two_tier.dir_url(src), _AnyPage())
    md = _state["md"]
    md.reset()
    title = str(meta.get("title") or slug)
    _write(url, title, folder, lean_index(md.convert(body), folder), True, str(meta.get("type") or ""))


# A claim's search entry is its title, header lines and subclaims; its evidence entries, discussion and
# related claims stay on the page but out of Pagefind's index (2026-12-17: on a 3,000-claim sample the
# index fell from 3.0 KB to 1.2 KB a claim, about 180 MB across the long tail, with no page removed).
_EVIDENCE_H2 = re.compile(r'<h2 id="evidence"')


def lean_index(body_html: str, folder: str) -> str:
    if folder != "claims":
        return body_html
    m = _EVIDENCE_H2.search(body_html)
    return body_html if not m else body_html[:m.start()] + "<div data-pagefind-ignore>" + body_html[m.start():] + "</div>"


class _AnyPage:
    """A set that contains every page: rewrite_links then rewrites every .md link."""
    def __contains__(self, item):
        return True


def render_listings(folder: str) -> int:
    groups = two_tier.listing_groups(folder)
    nav = " · ".join(f'<a href="../{k}/">{html.escape(lab)}</a>' for k, lab, _ in groups)
    for key, label, rows in groups:
        items = "\n".join(
            f'<li><a href="../../{two_tier.quote(s)}/">{html.escape(t)}</a>'
            + (f" - {html.escape(d[:200])}" if d else "") + "</li>" for s, t, d in rows)
        body = (f"<h1>{two_tier.LABELS[folder]}: {html.escape(label)}</h1>\n<p>{nav}</p>\n"
                f"<ul>\n{items}\n</ul>")
        _write(f"{folder}/all/{key}/", f"{two_tier.LABELS[folder]}: {label}", folder, body, False)
    return len(groups)


NAV_JS = """/* Generated by scripts/build_longtail.py: the section menu on the long-tail pages.
 * One shared file, cached once, so a page carries a script tag instead of the whole menu
 * (the full Material sidebar was most of every page's weight; see docs_hooks/two_tier.py). */
(function () {
var NAV = %s, LETTERS = %s, FOOT = %s;
var s = document.currentScript, root = s.getAttribute("data-root") || "",
    folder = s.getAttribute("data-folder") || "", here = location.pathname;
function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }
function link(label, url, current) {
  var a = el("a", current ? "lt-nav__current" : "", label); a.href = root + url;
  if (current) a.setAttribute("aria-current", "page"); return a;
}
var aside = el("nav", "lt-nav"); aside.id = "lt-nav"; aside.setAttribute("aria-label", "Sections");
var ul = el("ul");
NAV.forEach(function (item) {
  var li = el("li");
  if (item[1] !== null) li.appendChild(link(item[0], item[1], item[1] === folder + "/"));
  else li.appendChild(el("span", "lt-nav__group", item[0]));
  if (item[2].length) {
    var sub = el("ul");
    item[2].forEach(function (c) {
      var cli = el("li"), cur = c[1] === folder + "/";
      cli.appendChild(link(c[0], c[1], cur));
      if (cur && LETTERS[folder]) {
        var letters = el("div", "lt-nav__letters");
        LETTERS[folder].forEach(function (g) {
          var url = folder + "/all/" + g[0] + "/";
          letters.appendChild(link(g[1], url, here.slice(-url.length - 1) === "/" + url));
        });
        cli.appendChild(letters);
      }
      sub.appendChild(cli);
    });
    li.appendChild(sub);
  }
  ul.appendChild(li);
});
aside.appendChild(ul);
var main = document.querySelector(".lt-main"), wrap = el("div", "lt-body");
main.parentNode.insertBefore(wrap, main); wrap.appendChild(aside); wrap.appendChild(main);
var btn = document.querySelector(".lda-bar .lda-menu");
btn.addEventListener("click", function () {
  var open = document.body.classList.toggle("lt-nav-open"); btn.setAttribute("aria-expanded", open ? "true" : "false");
});
document.body.insertAdjacentHTML("beforeend", FOOT.split("{home}").join(root || "./"));
document.body.classList.add("lt-has-nav");
})();
"""


def _nav_entries(items) -> list:
    """mkdocs.yml's nav as [label, url or None, [[label, url], ...]], urls relative to the site root."""
    out = []
    for item in items:
        (label, target), = item.items()
        if isinstance(target, list):
            out.append([label, None, [[l, two_tier.dir_url(t)] for c in target for l, t in c.items()]])
        else:
            out.append([label, two_tier.dir_url(target), []])
    return out


def render_nav() -> None:
    """Write assets/javascripts/lt-nav.js: mkdocs.yml's nav, so both tiers show the same sections,
    and each long-tail folder's letter pages, shown under the section a reader is in."""
    import json
    nav = _nav_entries(_state["yaml"].safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))["nav"])
    letters = {f: [[k, lab] for k, lab, _ in two_tier.listing_groups(f)] for f in two_tier.LONGTAIL_FOLDERS}
    out = _state["site"] / "assets" / "javascripts" / "lt-nav.js"
    out.parent.mkdir(parents=True, exist_ok=True)
    dump = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    out.write_text(NAV_JS % (dump(nav), dump(letters), dump(lda_bar.footer("wiki", "{home}", two_tier.LAZULI))), encoding="utf-8")


# The style and the palette script every long-tail page shares, written once rather than inline on
# each of tens of thousands of pages (about 1 KB a page; 2026-10-31, GitHub Pages size). The palette
# script still runs synchronously at the top of <body>, so the saved scheme applies before paint.
LT_CSS = """.lt-main{max-width:52rem;margin:0 auto;padding:1rem 1.2rem 3rem}
"""
LT_PALETTE_JS = ('var here=document.currentScript,at=here.dataset.root||"./",p=null,d=document.body;'
                 'try{p=JSON.parse(localStorage.getItem(new URL(at,location).pathname+".__palette"))}catch(e){}'
                 'var c=p&&p.color||{},m=(/dark|light/.exec(c.media)||[c.scheme=="slate"?"dark":""])[0];'  # as in lda-bar.js
                 'if(m=="dark"||!m&&matchMedia("(prefers-color-scheme: dark)").matches)d.setAttribute("data-md-color-scheme","slate");'
                 'here.insertAdjacentHTML("afterend",%s.split("{home}").join(at));'
                 'var t=document.createElement("script");t.src=at+"branding/lda-bar.js?v=@V@";t.dataset.palette=at;document.head.appendChild(t);')


def palette_js() -> str:
    """The saved scheme and the shared header, written at the top of <body> before the page is drawn. The header is in
    this one cached file and not in each long-tail page."""
    menu = (f'<button type="button" class="lda-menu" aria-controls="lt-nav" aria-expanded="false" aria-label="Menu" title="Menu">'
            f'{two_tier.MENU_ICON}</button>')
    bar = lda_bar.header("wiki", "{home}", lead=menu, search=two_tier.HEADER_SEARCH.format(rel="{home}"))
    return LT_PALETTE_JS.replace("@V@", two_tier.VERSION) % json.dumps(bar, ensure_ascii=False)


def render_assets() -> None:
    site = _state["site"]
    (site / "assets" / "stylesheets").mkdir(parents=True, exist_ok=True)
    (site / "assets" / "javascripts").mkdir(parents=True, exist_ok=True)
    (site / "assets" / "stylesheets" / "lt.css").write_text(LT_CSS, encoding="utf-8")
    (site / "assets" / "javascripts" / "lt-palette.js").write_text("(function(){" + palette_js() + "})();\n", encoding="utf-8")


def render_legend() -> None:
    """The one shared copy of the claim pages' evidence-code legend, open."""
    import textwrap
    pm = _state["pm"]
    saved, pm.LEGEND_URL = pm.LEGEND_URL, None
    text = pm._evidence_legend(None)
    pm.LEGEND_URL = saved
    body = textwrap.dedent(text.split('"Reading the evidence codes"', 1)[1])
    body = "# Reading the evidence codes\n" + body.replace("    **This claim:** no standardized effect", "")
    body = "\n".join(l for l in body.split("\n") if not l.startswith("**This claim:**"))
    body = two_tier.rewrite_links(body, "claims/evidence-codes.md", "claims/evidence-codes/", _AnyPage())
    md = _state["md"]
    md.reset()
    _write("claims/evidence-codes/", "Reading the evidence codes", "claims", md.convert(body), False)


# ------------------------------------------------------------- --compress (opt-in)
# GitHub Pages caps a site at 1 GB, and the long tail is most of it. With --compress, run after
# Pagefind has indexed the full pages, each long-tail page's article moves into a gzipped JSON
# shard beside its folder, and its index.html becomes a stub the shared loader fills in the
# browser. The repo is unchanged; only how the pages are served changes (maintainer, 2026-10-31:
# shrink the site by changing how pages render, never by taking a page out of the repo).
#
# The shard is computed from the page's own URL: FNV-1a of the slug's UTF-8 bytes, modulo the
# folder's shard count. The count is a power of two at about SHARD_PAGES pages a shard, so it
# changes only when a folder doubles, and a batch that edits one claim rewrites one shard, not
# every shard (each deploy is a commit on gh-pages, and unchanged files cost it nothing).
SHARD_PAGES = 100
SHARD_DIR = "lt-shards"     # not "_lt": a leading underscore is dropped by Jekyll if .nojekyll goes

_ARTICLE = re.compile(r'<article class="md-typeset"[^>]*>\n(.*)\n</article></main>', re.S)

STUB = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} - Learning Design Wiki</title>
{desc_meta}<link rel="icon" href="{rel}branding/lda-monogram-dawn.svg" type="image/svg+xml">
{css}
</head>
<body dir="ltr" data-md-color-scheme="default" data-md-color-primary="custom" data-md-color-accent="custom">
<script src="{rel}assets/javascripts/lt-page.js?v=@V@" data-root="{rel}" data-folder="{folder}" data-n="{n}"></script>
<main class="lt-main"><article class="md-typeset">
<h1>{title}</h1>
{desc_p}
<p id="lt-fallback"><a href="{src}">Read this page on GitHub</a> · <a href="{rel}{folder}/">All {lower}</a></p>
</article></main>
</body>
</html>
"""

# The loader, one shared file. The palette runs first and synchronously, as lt-palette.js does on
# the full pages, so a dark-mode reader never sees the light scheme. GitHub Pages serves a .gz as
# application/gzip with no Content-Encoding, so the browser hands over the raw gzip bytes and the
# page inflates them itself; a server that does set Content-Encoding has already inflated them, so
# the gzip magic number decides. Where the shard cannot be read (no DecompressionStream before
# Safari 16.4 and Firefox 113, or a shard from another deploy still cached), the stub stays: title,
# description and a link to the page's source on GitHub. The footer (the licence line, 0.5 KB) is
# added by the loader with the text it belongs to, not repeated in every stub.
LOADER_JS = """/* Generated by scripts/build_longtail.py --compress: fills a long-tail stub page from its shard. */
(function () {
var d = document.currentScript.dataset, root = d.root || "", folder = d.folder, n = +d.n;
var FOOTER = %s;
%s
var parts = location.pathname.replace(/index\\.html$/, "").split("/").filter(Boolean);
var slug = decodeURIComponent(parts[parts.length - 1] || "");
var b = new TextEncoder().encode(slug), h = 0x811c9dc5;
for (var i = 0; i < b.length; i++) { h ^= b[i]; h = Math.imul(h, 0x01000193) >>> 0; }
var url = root + folder + "/%s/" + (h %% n) + ".json.gz";
function inflate(buf) {
  var u = new Uint8Array(buf);
  if (u[0] !== 0x1f || u[1] !== 0x8b) return new TextDecoder().decode(u);
  return new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream("gzip"))).text();
}
var text = fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); })
  .then(inflate).then(JSON.parse);
function ready() {
  var nav = document.createElement("script");
  nav.src = root + "assets/javascripts/lt-nav.js?v=@V@";
  nav.setAttribute("data-root", root); nav.setAttribute("data-folder", folder);
  document.body.appendChild(nav);
  var foot = document.createElement("footer");
  foot.className = "lt-footer"; foot.innerHTML = FOOTER;
  document.body.insertBefore(foot, nav);
  text.then(function (shard) {
    if (!(slug in shard)) throw new Error("not in shard");
    document.querySelector(".lt-main article").innerHTML = shard[slug];
    if (location.hash) {
      var t = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      if (t) t.scrollIntoView();
    }
  }).catch(function (e) {
    var f = document.getElementById("lt-fallback");
    if (f) f.insertAdjacentText("afterbegin", "The full text did not load here. ");
  });
}
if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", ready); else ready();
})();
"""


def fnv1a(text: str) -> int:
    h = 0x811c9dc5
    for byte in text.encode("utf-8"):
        h = ((h ^ byte) * 0x01000193) & 0xFFFFFFFF
    return h


def shard_count(pages: int) -> int:
    n = 1
    while n * SHARD_PAGES < pages:
        n *= 2
    return n


def _description(folder: str, slug: str) -> str:
    """The frontmatter description. two_tier._scan reads a page's first 4 KB, and on a claim with a
    long sources list the description comes after that."""
    text = (ROOT / folder / f"{slug}.md").read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    return two_tier._scalar(re.search(r"^description:\s*(.+)$", m.group(1), re.M)) if m else ""


def sampled(owned) -> set:
    """Every long-tail page, or with LONGTAIL_SAMPLE=N the first N of each folder: a pull request's preview shows
    how pages render, and a full one is a second copy of the site beside the real one (2026-12-23: 1,519 MB)."""
    n = int(os.environ.get("LONGTAIL_SAMPLE") or 0)
    if not n:
        return set(owned)
    seen, keep = {}, set()
    for page in sorted(owned):
        folder = page.split("/")[0]
        seen[folder] = seen.get(folder, 0) + 1
        if seen[folder] <= n:
            keep.add(page)
    return keep


def compress(site: Path, css: list) -> None:
    """Move each long-tail page's article into its folder's shards and write its stub."""
    import gzip
    import json
    import yaml
    footer = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8")).get("copyright", "")
    palette = "(function(){" + palette_js() + "})();"
    (site / "assets" / "javascripts" / "lt-page.js").write_text(
        LOADER_JS.replace("@V@", two_tier.VERSION) % (json.dumps(footer, ensure_ascii=False), palette, SHARD_DIR), encoding="utf-8")
    scan = two_tier._scan(ROOT)
    owned = sampled(two_tier.longtail(ROOT))
    total = 0
    for folder in two_tier.LONGTAIL_FOLDERS:
        rows = [(slug, t, d) for slug, t, d, _ in scan[folder] if f"{folder}/{slug}" in owned]
        assert SHARD_DIR not in {r[0] for r in rows}, f"a page in {folder} is named {SHARD_DIR}"
        if not rows:
            continue
        n = shard_count(len(rows))
        shards = {}
        rel = "../../"
        for slug, title, desc in rows:
            desc = _description(folder, slug) or desc
            page = site / folder / slug / "index.html"
            m = _ARTICLE.search(page.read_text(encoding="utf-8"))
            if not m:
                sys.exit(f"{page}: no long-tail article (was it rendered by this script?)")
            shards.setdefault(fnv1a(slug) % n, {})[slug] = m.group(1)
            page.write_text(STUB.replace("@V@", two_tier.VERSION).format(
                title=html.escape(title), rel=rel,
                desc_meta=f'<meta name="description" content="{html.escape(desc)}">\n' if desc else "",
                # A claim's description is often its title again: say it once on the page.
                desc_p=f"<p>{html.escape(desc)}</p>" if desc and desc != title else "", n=n, folder=folder,
                css="\n".join(f'<link rel="stylesheet" href="{rel}{c}">' for c in css),
                lower=two_tier.LABELS[folder].lower(),
                src=html.escape(f"https://github.com/Learning-Design-Alliance/learning-wiki/blob/main/"
                                f"{folder}/{quote(slug)}.md")), encoding="utf-8")
        out = site / folder / SHARD_DIR
        out.mkdir(exist_ok=True)
        for k, pages in shards.items():
            data = json.dumps(pages, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            # mtime=0: the same pages give the same bytes, so an unchanged shard is an unchanged file.
            (out / f"{k}.json.gz").write_bytes(gzip.compress(data.encode("utf-8"), 9, mtime=0))
        print(f"{folder}: {len(rows)} page(s) into {len(shards)} of {n} shard(s)")
        total += len(rows)
    print(f"compressed {total} long-tail page(s) in {site}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--site", default=str(ROOT / "site"))
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 4)
    ap.add_argument("--compress", action="store_true",
                    help="after Pagefind: move long-tail articles into gzipped shards, leave stubs")
    args = ap.parse_args()
    site = Path(args.site)
    css = sorted(str(p.relative_to(site)) for p in (site / "assets" / "stylesheets").glob("main.*.min.css"))
    css += sorted(str(p.relative_to(site)) for p in (site / "assets" / "stylesheets").glob("palette.*.min.css"))
    css += [f"{c}?v={two_tier.VERSION}" for c in ("branding/lda-theme.css", "branding/lda-bar.css", "assets/stylesheets/lt.css")]
    if not css[0].startswith("assets/"):
        sys.exit(f"no Material stylesheet in {site}/assets: run mkdocs build first")
    if args.compress:
        compress(site, css)
        return
    owned = sorted(two_tier.longtail(ROOT))
    _init(str(site), css, set(owned))
    assert "claims/evidence-codes" not in owned, "a claim's slug collides with the legend page"
    render_assets()
    render_legend()
    render_nav()
    for folder in two_tier.LONGTAIL_FOLDERS:
        print(f"{folder}: {render_listings(folder)} listing page(s)")
    with ProcessPoolExecutor(args.workers, initializer=_init, initargs=(str(site), css, set(owned))) as ex:
        pages = sorted(sampled(owned))
        list(ex.map(render_page, pages, chunksize=200))
    print(f"rendered {len(pages)} long-tail page(s) into {site}")


if __name__ == "__main__":
    main()
