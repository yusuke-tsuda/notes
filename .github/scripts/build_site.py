from __future__ import annotations

import html
import pathlib
import re
import shutil
import urllib.parse

import markdown
from markdown.extensions.toc import slugify_unicode

SRC_ROOT = pathlib.Path(".")
OUT_ROOT = pathlib.Path("_site")

SKIP_TOP_LEVEL = {".git", ".github", "_site"}
EXCLUDED_REL_PATHS = {"数学/はてなバックアップ"}

FRONT_MATTER_RE = re.compile(
    r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)",
    re.DOTALL,
)
YAML_KEY_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*\s*:")
TITLE_LINE_RE = re.compile(r'^title:\s*(.+?)\s*$', re.MULTILINE)
DATE_PREFIX_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})_")
HEADING_RE = re.compile(r"^#\s+(.+?)\s*$")
HREF_RE = re.compile(r'(<a\b[^>]*?\bhref=")([^"]+)(")', re.IGNORECASE)

BASE_CSS = """
    :root {
      color-scheme: light dark;
      --bg: #ffffff;
      --fg: #1f2328;
      --muted: #59636e;
      --border: #d1d9e0;
      --surface: #f6f8fa;
      --link: #0969da;
    }
    @media (prefers-color-scheme: dark) {
      :root {
        --bg: #0d1117;
        --fg: #e6edf3;
        --muted: #8b949e;
        --border: #30363d;
        --surface: #161b22;
        --link: #58a6ff;
      }
    }
    * { box-sizing: border-box; }
    body {
      margin: 0 auto;
      max-width: 920px;
      padding: 2rem 1.25rem 4rem;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Hiragino Sans",
        "Hiragino Kaku Gothic ProN", "Yu Gothic", Meiryo, sans-serif;
      line-height: 1.75;
      background: var(--bg);
      color: var(--fg);
    }
    a { color: var(--link); text-decoration: none; }
    a:hover { text-decoration: underline; }
    .site-nav {
      margin-bottom: 1.5rem;
      padding-bottom: 0.75rem;
      border-bottom: 1px solid var(--border);
      font-size: 0.95rem;
    }
    h1, h2, h3, h4 { line-height: 1.35; margin-top: 1.8em; }
    h1 {
      margin-top: 0.4em;
      padding-bottom: 0.35em;
      border-bottom: 1px solid var(--border);
    }
    img { max-width: 100%; height: auto; border-radius: 4px; }
    code {
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 0.9em;
      background: var(--surface);
      padding: 0.15em 0.35em;
      border-radius: 4px;
    }
    pre {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 1rem;
      overflow-x: auto;
      line-height: 1.5;
    }
    pre code { background: none; padding: 0; font-size: 0.875em; }
    pre.mermaid {
      background: var(--surface);
      text-align: center;
    }
    blockquote {
      margin: 1rem 0;
      padding: 0.25rem 1rem;
      border-left: 4px solid var(--border);
      color: var(--muted);
      background: var(--surface);
      border-radius: 0 4px 4px 0;
    }
    table {
      border-collapse: collapse;
      width: 100%;
      margin: 1rem 0;
      display: block;
      overflow-x: auto;
    }
    th, td {
      border: 1px solid var(--border);
      padding: 0.45rem 0.75rem;
      text-align: left;
    }
    th { background: var(--surface); }
    hr { border: none; border-top: 1px solid var(--border); margin: 2rem 0; }
    .arithmatex { overflow-x: auto; }
    div.arithmatex { margin: 1rem 0; }
    .note-date {
      color: var(--muted);
      font-size: 0.875rem;
      margin-right: 0.5rem;
      font-variant-numeric: tabular-nums;
    }
    .index-list { padding-left: 1.4rem; }
    .index-list li { margin: 0.3rem 0; }
"""

MATHJAX_SNIPPET = """  <script>
    window.MathJax = {
      tex: {
        inlineMath: [["\\\\(", "\\\\)"]],
        displayMath: [["\\\\[", "\\\\]"]],
        processEscapes: true
      },
      options: {
        ignoreHtmlClass: ".*|",
        processHtmlClass: "arithmatex"
      }
    };
  </script>
  <script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
"""

MERMAID_SNIPPET = """  <script type="module">
    import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
    mermaid.initialize({ startOnLoad: true });
  </script>
"""


def is_excluded(rel_path: pathlib.Path) -> bool:
    if not rel_path.parts:
        return False
    if rel_path.parts[0] in SKIP_TOP_LEVEL:
        return True
    rel_posix = rel_path.as_posix()
    for excluded in EXCLUDED_REL_PATHS:
        if rel_posix == excluded or rel_posix.startswith(excluded + "/"):
            return True
    return False


def split_front_matter(text: str) -> tuple[dict[str, str], str]:
    match = FRONT_MATTER_RE.match(text)
    if not match:
        return {}, text
    block = match.group(1)
    if not any(YAML_KEY_RE.match(line) for line in block.splitlines()):
        return {}, text
    meta: dict[str, str] = {}
    title_match = TITLE_LINE_RE.search(block)
    if title_match:
        raw_title = title_match.group(1).strip()
        if len(raw_title) >= 2 and raw_title[0] == raw_title[-1] and raw_title[0] in {'"', "'"}:
            raw_title = raw_title[1:-1]
        meta["title"] = raw_title
    return meta, text[match.end():]


def extract_title(meta: dict[str, str], body: str, fallback: str) -> str:
    if meta.get("title"):
        return meta["title"]
    in_fence = False
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if stripped.startswith("##"):
            break
        m = HEADING_RE.match(stripped)
        if m:
            return m.group(1).strip()
    return fallback


def mermaid_fence_formatter(source, language, css_class, options, md, **kwargs):
    return f'<pre class="{css_class}">{html.escape(source)}</pre>'


def rewrite_md_links(html_text: str) -> str:
    def repl(match: re.Match[str]) -> str:
        prefix, raw_href, suffix = match.groups()
        href = html.unescape(raw_href)
        parsed = urllib.parse.urlsplit(href)
        if parsed.scheme or parsed.netloc or not parsed.path:
            return match.group(0)
        if parsed.path.lower().endswith(".md"):
            new_path = parsed.path[:-3] + ".html"
            new_href = urllib.parse.urlunsplit(
                (parsed.scheme, parsed.netloc, new_path, parsed.query, parsed.fragment)
            )
            return f"{prefix}{html.escape(new_href, quote=True)}{suffix}"
        return match.group(0)

    return HREF_RE.sub(repl, html_text)


def create_markdown_converter() -> markdown.Markdown:
    return markdown.Markdown(
        extensions=[
            "tables",
            "toc",
            "pymdownx.arithmatex",
            "pymdownx.superfences",
        ],
        extension_configs={
            "toc": {
                "slugify": slugify_unicode,
            },
            "pymdownx.arithmatex": {
                "generic": True,
                "smart_dollar": False,
            },
            "pymdownx.superfences": {
                "custom_fences": [
                    {
                        "name": "mermaid",
                        "class": "mermaid",
                        "format": mermaid_fence_formatter,
                    }
                ],
            },
        },
    )


def render_page(title: str, body_html: str, index_href: str) -> str:
    head_scripts = ""
    if 'class="arithmatex"' in body_html:
        head_scripts += MATHJAX_SNIPPET
    if 'class="mermaid"' in body_html:
        head_scripts += MERMAID_SNIPPET

    return f"""<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} - notes</title>
  <style>{BASE_CSS}  </style>
{head_scripts}</head>
<body>
  <nav class="site-nav"><a href="{html.escape(index_href, quote=True)}">&larr; 一覧へ戻る</a></nav>
  <main>
{body_html}
  </main>
</body>
</html>
"""


def render_index(entries: list[tuple[pathlib.Path, str]]) -> str:
    grouped: dict[str, list[tuple[pathlib.Path, str]]] = {}
    for rel_md, title in entries:
        group = "." if rel_md.parent == pathlib.Path(".") else rel_md.parent.as_posix()
        grouped.setdefault(group, []).append((rel_md, title))

    sections: list[str] = []
    ordered_groups = ["."] + sorted(g for g in grouped if g != ".")
    for group in ordered_groups:
        if group not in grouped:
            continue
        heading = "ルート" if group == "." else group
        items: list[str] = []
        for rel_md, title in sorted(grouped[group], key=lambda item: item[0].as_posix()):
            rel_html = rel_md.with_suffix(".html").as_posix()
            href = "./" + urllib.parse.quote(rel_html, safe="/")
            date_match = DATE_PREFIX_RE.match(rel_md.name)
            date_html = (
                f'<span class="note-date">{html.escape(date_match.group(1))}</span>'
                if date_match
                else ""
            )
            items.append(
                f'      <li>{date_html}<a href="{href}">{html.escape(title)}</a></li>'
            )
        sections.append(
            f'    <section>\n      <h2>{html.escape(heading)}</h2>\n'
            f'      <ul class="index-list">\n' + "\n".join(items) + "\n      </ul>\n    </section>"
        )

    return f"""<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>notes</title>
  <style>{BASE_CSS}  </style>
</head>
<body>
  <main>
    <h1>notes</h1>
{chr(10).join(sections)}
  </main>
</body>
</html>
"""


def main() -> None:
    if OUT_ROOT.exists():
        shutil.rmtree(OUT_ROOT)
    OUT_ROOT.mkdir(parents=True, exist_ok=True)

    md_entries: list[tuple[pathlib.Path, str]] = []
    converter = create_markdown_converter()

    for path in sorted(SRC_ROOT.rglob("*")):
        rel = path.relative_to(SRC_ROOT)
        if is_excluded(rel) or path.is_dir():
            continue
        if rel == pathlib.Path("index.html"):
            continue

        if path.suffix.lower() == ".md":
            raw_text = path.read_text(encoding="utf-8", errors="replace")
            meta, body = split_front_matter(raw_text)
            title = extract_title(meta, body, rel.stem)
            converter.reset()
            body_html = converter.convert(body)
            body_html = rewrite_md_links(body_html)

            depth = len(rel.parts) - 1
            index_href = ("../" * depth) + "index.html"
            out_path = OUT_ROOT / rel.with_suffix(".html")
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(
                render_page(title, body_html, index_href),
                encoding="utf-8",
            )
            md_entries.append((rel, title))
        else:
            dest = OUT_ROOT / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, dest)

    (OUT_ROOT / "index.html").write_text(
        render_index(md_entries),
        encoding="utf-8",
    )
    print(f"Built {len(md_entries)} markdown pages into {OUT_ROOT}/")


if __name__ == "__main__":
    main()
