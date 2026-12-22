#!/usr/bin/env python3
"""
edu_ws 인터랙티브 HTML 대시보드 빌더
- notes/books, notes/papers, topics, wishlist, config/{taxonomy,venues,glossary}.yaml을 읽어
  1) indexes/catalog.json 생성
  2) site/data.js + site/index.html 생성 (서버 없이 브라우저로 바로 열람 가능)
- 본문 내 glossary 약어에 마우스 호버/클릭 툴팁 자동 삽입 (한국어 조사 결합 포함, SVG/코드/수식 제외)
"""

from __future__ import annotations

import html
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
NOTES_DIR = ROOT / "notes"
TOPICS_DIR = ROOT / "topics"
WISHLIST_DIR = ROOT / "wishlist"
INDEXES_DIR = ROOT / "indexes"
SITE_DIR = ROOT / "site"


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    if text.startswith("---\n") or text.startswith("---\r\n"):
        parts = re.split(r"^---\s*$", text, maxsplit=2, flags=re.MULTILINE)
        if len(parts) == 3:
            meta = yaml.safe_load(parts[1]) or {}
            return meta, parts[2].strip()
    return {}, text.strip()


class MarkdownRenderer:
    """외부 패키지 의존 없이 표, 수식, 인라인 SVG, 코드블록, 위키링크, 용어 툴팁을 안전하게 렌더링."""

    def __init__(self, glossary: dict[str, dict[str, Any]], note_titles: dict[str, str]):
        self.glossary = glossary
        self.note_titles = note_titles
        terms = sorted(glossary.keys(), key=len, reverse=True)
        if terms:
            escaped = "|".join(re.escape(t) for t in terms)
            # 앞뒤로 영숫자/언더스코어/하이픈이 아닌 경우 매칭 (한국어 조사 'MPC는', 'LQR을' 등 지원)
            self.glossary_re = re.compile(rf"(?<![A-Za-z0-9_-])({escaped})(?![A-Za-z0-9_-])")
        else:
            self.glossary_re = None

    def render(self, md: str) -> str:
        # 1. Raw HTML block (<div class="diagram-card">...</div>) 및 Fenced Code Block 보호
        placeholders: list[str] = []

        def store(raw_html: str) -> str:
            idx = len(placeholders)
            placeholders.append(raw_html)
            return f"@@BLOCK_{idx}@@"

        # Protect <div class="diagram-card"> ... </div>
        md = re.sub(
            r'<div\s+class="diagram-card"[\s\S]*?</div>',
            lambda m: store(m.group(0)),
            md,
        )

        # Protect standalone <svg ...>...</svg>
        md = re.sub(
            r"<svg[\s\S]*?</svg>",
            lambda m: store(m.group(0)),
            md,
        )

        # Protect fenced code blocks ```lang ... ```
        def code_fence_sub(m: re.Match[str]) -> str:
            lang = (m.group(1) or "").strip()
            code = m.group(2)
            if lang == "mermaid":
                return store(f'<div class="mermaid-block"><pre class="mermaid">{html.escape(code)}</pre></div>')
            return store(f'<pre class="code-block"><code class="lang-{html.escape(lang)}">{html.escape(code)}</code></pre>')

        md = re.sub(r"```([A-Za-z0-9_-]*)\n([\s\S]*?)```", code_fence_sub, md)

        # Protect display math $$...$$
        md = re.sub(
            r"\$\$([\s\S]*?)\$\$",
            lambda m: store(f'<div class="math-display">\\[{html.escape(m.group(1).strip())}\\]</div>'),
            md,
        )

        # Parse block-level markdown line by line
        lines = md.splitlines()
        out: list[str] = []
        i = 0
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()

            if not stripped:
                i += 1
                continue

            if re.fullmatch(r"@@BLOCK_\d+@@", stripped):
                out.append(stripped)
                i += 1
                continue

            # Horizontal rule
            if re.fullmatch(r"[-*_]{3,}", stripped):
                out.append("<hr/>")
                i += 1
                continue

            # Headings
            h_match = re.match(r"^(#{1,6})\s+(.*)$", stripped)
            if h_match:
                level = len(h_match.group(1))
                out.append(f"<h{level}>{self._render_inline(h_match.group(2))}</h{level}>")
                i += 1
                continue

            # Blockquote
            if stripped.startswith(">"):
                q_lines: list[str] = []
                while i < len(lines) and lines[i].strip().startswith(">"):
                    q_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                    i += 1
                out.append(f"<blockquote>{self._render_inline(' '.join(q_lines))}</blockquote>")
                continue

            # Markdown Table
            if "|" in stripped and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$", lines[i + 1]):
                header_cells = self._split_table_row(stripped)
                i += 2
                rows: list[list[str]] = []
                while i < len(lines) and "|" in lines[i] and lines[i].strip():
                    rows.append(self._split_table_row(lines[i].strip()))
                    i += 1
                thead = "".join(f"<th>{self._render_inline(c)}</th>" for c in header_cells)
                tbody = "".join(
                    "<tr>" + "".join(f"<td>{self._render_inline(c)}</td>" for c in r) + "</tr>"
                    for r in rows
                )
                out.append(f'<div class="table-wrap"><table><thead><tr>{thead}</tr></thead><tbody>{tbody}</tbody></table></div>')
                continue

            # Unordered list / Task list
            if re.match(r"^[-*+]\s+", stripped):
                items: list[str] = []
                while i < len(lines) and re.match(r"^\s*[-*+]\s+", lines[i]):
                    item_text = re.sub(r"^\s*[-*+]\s+", "", lines[i])
                    if item_text.startswith("[ ] "):
                        items.append(f'<li class="task-item"><span class="checkbox">☐</span> {self._render_inline(item_text[4:])}</li>')
                    elif item_text.startswith("[x] ") or item_text.startswith("[X] "):
                        items.append(f'<li class="task-item done"><span class="checkbox">☑</span> {self._render_inline(item_text[4:])}</li>')
                    else:
                        items.append(f"<li>{self._render_inline(item_text)}</li>")
                    i += 1
                out.append("<ul>" + "".join(items) + "</ul>")
                continue

            # Ordered list
            if re.match(r"^\d+\.\s+", stripped):
                items = []
                while i < len(lines) and re.match(r"^\s*\d+\.\s+", lines[i]):
                    item_text = re.sub(r"^\s*\d+\.\s+", "", lines[i])
                    items.append(f"<li>{self._render_inline(item_text)}</li>")
                    i += 1
                out.append("<ol>" + "".join(items) + "</ol>")
                continue

            # Paragraph
            p_lines = [stripped]
            i += 1
            while i < len(lines):
                nxt = lines[i].strip()
                if (
                    not nxt
                    or re.fullmatch(r"@@BLOCK_\d+@@", nxt)
                    or nxt.startswith("#")
                    or nxt.startswith(">")
                    or re.match(r"^[-*+]\s+", nxt)
                    or re.match(r"^\d+\.\s+", nxt)
                    or re.fullmatch(r"[-*_]{3,}", nxt)
                ):
                    break
                p_lines.append(nxt)
                i += 1
            out.append(f"<p>{self._render_inline(' '.join(p_lines))}</p>")

        html_out = "\n".join(out)
        for idx, block in enumerate(placeholders):
            html_out = html_out.replace(f"@@BLOCK_{idx}@@", block)
        return html_out

    @staticmethod
    def _split_table_row(row: str) -> list[str]:
        row = row.strip()
        if row.startswith("|"):
            row = row[1:]
        if row.endswith("|"):
            row = row[:-1]
        return [c.strip() for c in row.split("|")]

    def _render_inline(self, text: str) -> str:
        tokens: list[str] = []

        def hold(snippet: str) -> str:
            idx = len(tokens)
            tokens.append(snippet)
            return f"@@TOK_{idx}@@"

        # Inline code `...`
        def inline_code_sub(m: re.Match[str]) -> str:
            raw = m.group(1)
            # If the inline code is literally a glossary term, make it interactive!
            if raw in self.glossary:
                safe = html.escape(raw)
                return hold(f'<span class="glossary-term" tabindex="0" data-term="{safe}">{safe}</span>')
            return hold(f"<code>{html.escape(raw)}</code>")

        text = re.sub(r"`([^`]+)`", inline_code_sub, text)

        # Inline math $...$
        text = re.sub(
            r"(?<!\\)\$([^$\n]+?)(?<!\\)\$",
            lambda m: hold(f'<span class="math-inline">\\({html.escape(m.group(1))}\\)</span>'),
            text,
        )

        # Markdown links [label](url)
        def link_sub(m: re.Match[str]) -> str:
            label = self._annotate_glossary(html.escape(m.group(1)))
            url = html.escape(m.group(2), quote=True)
            return hold(f'<a href="{url}" target="_blank" rel="noopener noreferrer">{label}</a>')

        text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link_sub, text)

        # Obsidian Wikilinks [[note-id]] or [[note-id|label]]
        def wiki_sub(m: re.Match[str]) -> str:
            raw = m.group(1)
            if "|" in raw:
                target, label = raw.split("|", 1)
            else:
                target = raw
                label = self.note_titles.get(target.strip(), target.strip())
            t_esc = html.escape(target.strip(), quote=True)
            l_esc = html.escape(label.strip())
            return hold(f'<a href="#note/{t_esc}" class="wiki-link" data-note-id="{t_esc}">{l_esc}</a>')

        text = re.sub(r"\[\[([^\]]+)\]\]", wiki_sub, text)

        # Escape remaining text before emphasis & glossary injection
        text = html.escape(text)

        # Bold **...** and Italic *...*
        text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
        text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)

        # Annotate glossary acronyms outside HTML tags and token placeholders
        text = self._annotate_glossary_html_safe(text)

        for idx, tok in enumerate(tokens):
            text = text.replace(f"@@TOK_{idx}@@", tok)
        return text

    def _annotate_glossary(self, escaped_text: str) -> str:
        if not self.glossary_re:
            return escaped_text

        def repl(m: re.Match[str]) -> str:
            term = m.group(1)
            return f'<span class="glossary-term" tabindex="0" data-term="{term}">{term}</span>'

        return self.glossary_re.sub(repl, escaped_text)

    def _annotate_glossary_html_safe(self, html_fragment: str) -> str:
        if not self.glossary_re:
            return html_fragment
        parts = re.split(r"(<[^>]+>|@@TOK_\d+@@)", html_fragment)
        for idx in range(0, len(parts), 2):
            if parts[idx]:
                parts[idx] = self._annotate_glossary(parts[idx])
        return "".join(parts)


def collect_markdown_files(base_dir: Path) -> list[Path]:
    if not base_dir.exists():
        return []
    return sorted(p for p in base_dir.rglob("*.md") if not p.name.startswith("_"))


def build() -> None:
    taxonomy = yaml.safe_load((CONFIG_DIR / "taxonomy.yaml").read_text(encoding="utf-8")) or {}
    venues = yaml.safe_load((CONFIG_DIR / "venues.yaml").read_text(encoding="utf-8")) or {}
    glossary_raw = yaml.safe_load((CONFIG_DIR / "glossary.yaml").read_text(encoding="utf-8")) or {}
    glossary: dict[str, dict[str, Any]] = glossary_raw.get("terms", {})

    # Pass 1: Read raw metadata for all notes to resolve wikilinks & backlinks
    raw_notes: list[tuple[Path, dict[str, Any], str]] = []
    note_titles: dict[str, str] = {}

    for folder, default_type in [(NOTES_DIR / "books", "book_chapter"), (NOTES_DIR / "papers", "paper")]:
        for path in collect_markdown_files(folder):
            meta, body = parse_frontmatter(path.read_text(encoding="utf-8"))
            note_id = meta.get("id") or path.stem
            meta["id"] = note_id
            meta.setdefault("type", default_type)
            meta.setdefault("title", path.stem)
            meta.setdefault("authors", [])
            meta.setdefault("year", None)
            meta.setdefault("venue", "Textbook" if meta["type"] == "book_chapter" else "Unknown")
            meta.setdefault("venue_tier", "Book" if meta["type"] == "book_chapter" else "Other")
            meta.setdefault("method", [])
            meta.setdefault("platform", [])
            meta.setdefault("system_scale", [])
            meta.setdefault("task", [])
            meta.setdefault("keywords", [])
            meta.setdefault("summary", "")
            meta.setdefault("relations", [])
            meta["source_file"] = str(path.relative_to(ROOT))
            note_titles[note_id] = meta["title"]
            raw_notes.append((path, meta, body))

    renderer = MarkdownRenderer(glossary=glossary, note_titles=note_titles)

    notes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []
    backlinks: dict[str, list[dict[str, Any]]] = {nid: [] for nid in note_titles}

    for _, meta, body in raw_notes:
        rendered_html = renderer.render(body)
        note_obj = dict(meta)
        note_obj["html"] = rendered_html
        note_obj["search_text"] = " ".join(
            [
                str(meta.get("title", "")),
                str(meta.get("book_title", "")),
                " ".join(meta.get("authors", [])),
                str(meta.get("venue", "")),
                " ".join(meta.get("keywords", [])),
                str(meta.get("summary", "")),
                re.sub(r"<[^>]+>", " ", rendered_html),
            ]
        ).lower()
        notes.append(note_obj)

        for rel in meta.get("relations", []) or []:
            target = rel.get("target")
            if target:
                rel_type = rel.get("type", "builds_on")
                rel_label = rel.get("label", rel_type)
                edges.append(
                    {
                        "source": target,  # 기반/선행 연구 -> 후속/확장 연구 방향
                        "target": meta["id"],
                        "type": rel_type,
                        "label": rel_label,
                    }
                )
                if target in backlinks:
                    backlinks[target].append(
                        {
                            "id": meta["id"],
                            "title": meta["title"],
                            "year": meta.get("year"),
                            "type": rel_type,
                            "label": rel_label,
                        }
                    )

    for n in notes:
        n["cited_by_local"] = backlinks.get(n["id"], [])

    # Topics
    topics: list[dict[str, Any]] = []
    for path in collect_markdown_files(TOPICS_DIR):
        meta, body = parse_frontmatter(path.read_text(encoding="utf-8"))
        topic_id = meta.get("id") or path.stem
        meta["id"] = topic_id
        meta.setdefault("title", path.stem)
        meta.setdefault("updated", "")
        meta.setdefault("method", [])
        meta.setdefault("platform", [])
        meta.setdefault("system_scale", [])
        meta.setdefault("summary", "")
        meta["source_file"] = str(path.relative_to(ROOT))
        meta["html"] = renderer.render(body)
        topics.append(meta)

    # Wishlist
    wishlist_main = ""
    main_wish_path = WISHLIST_DIR / "to_acquire.md"
    if main_wish_path.exists():
        _, w_body = parse_frontmatter(main_wish_path.read_text(encoding="utf-8"))
        wishlist_main = renderer.render(w_body)

    daily_reports: list[dict[str, Any]] = []
    daily_dir = WISHLIST_DIR / "daily"
    if daily_dir.exists():
        for path in sorted(daily_dir.glob("*.md"), reverse=True):
            meta, body = parse_frontmatter(path.read_text(encoding="utf-8"))
            daily_reports.append(
                {
                    "date": meta.get("date") or path.stem,
                    "title": meta.get("title") or f"{path.stem} 탐색 리포트",
                    "source_file": str(path.relative_to(ROOT)),
                    "html": renderer.render(body),
                }
            )

    built_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    # 1. Write compact catalog.json (without full HTML) for scripts & daily scout
    INDEXES_DIR.mkdir(parents=True, exist_ok=True)
    catalog = {
        "built_at": built_at,
        "stats": {
            "total_notes": len(notes),
            "papers": sum(1 for n in notes if n["type"] == "paper"),
            "book_chapters": sum(1 for n in notes if n["type"] == "book_chapter"),
            "topics": len(topics),
            "glossary_terms": len(glossary),
            "relations": len(edges),
        },
        "notes": [
            {k: v for k, v in n.items() if k not in ("html", "search_text")}
            for n in notes
        ],
        "topics": [
            {k: v for k, v in t.items() if k != "html"}
            for t in topics
        ],
        "edges": edges,
    }
    (INDEXES_DIR / "catalog.json").write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # 2. Write site/data.js and site/index.html
    SITE_DIR.mkdir(parents=True, exist_ok=True)
    payload = {
        "built_at": built_at,
        "taxonomy": taxonomy.get("axes", {}),
        "venues": venues.get("venues", {}),
        "glossary": glossary,
        "notes": notes,
        "edges": edges,
        "topics": topics,
        "wishlist": {
            "main_html": wishlist_main,
            "daily": daily_reports,
        },
    }
    data_js = "window.EDU_WS_DATA = " + json.dumps(payload, ensure_ascii=False) + ";\n"
    (SITE_DIR / "data.js").write_text(data_js, encoding="utf-8")
    (SITE_DIR / "index.html").write_text(HTML_TEMPLATE, encoding="utf-8")
    (SITE_DIR / ".nojekyll").write_text("", encoding="utf-8")

    print(
        f"[OK] Built site ({built_at}): "
        f"{catalog['stats']['book_chapters']} book chapters, "
        f"{catalog['stats']['papers']} papers, "
        f"{catalog['stats']['topics']} topics, "
        f"{catalog['stats']['glossary_terms']} glossary terms, "
        f"{catalog['stats']['relations']} relations."
    )
    print(f"     Open: {SITE_DIR / 'index.html'}")


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>edu_ws — Robotics · Control · AI 지식 베이스</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" />
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
  <style>
    :root {
      --bg: #f8fafc;
      --surface: #ffffff;
      --surface-alt: #f1f5f9;
      --border: #e2e8f0;
      --text: #0f172a;
      --text-muted: #475569;
      --primary: #2563eb;
      --primary-soft: #eff6ff;
      --book: #059669;
      --book-soft: #ecfdf5;
      --conf: #7c3aed;
      --conf-soft: #f5f3ff;
      --amber: #d97706;
      --amber-soft: #fffbeb;
      --shadow: 0 1px 3px rgba(15, 23, 42, 0.08), 0 1px 2px rgba(15, 23, 42, 0.04);
      --shadow-lg: 0 12px 30px rgba(15, 23, 42, 0.14);
      --radius: 12px;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Pretendard", "Noto Sans KR", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.65;
    }
    /* Header */
    header {
      position: sticky;
      top: 0;
      z-index: 40;
      background: rgba(255, 255, 255, 0.94);
      backdrop-filter: blur(8px);
      border-bottom: 1px solid var(--border);
      padding: 0 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      height: 62px;
      gap: 16px;
    }
    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
      font-weight: 700;
      font-size: 16px;
      white-space: nowrap;
    }
    .brand-badge {
      background: linear-gradient(135deg, #2563eb, #7c3aed);
      color: #fff;
      padding: 4px 10px;
      border-radius: 8px;
      font-size: 12px;
      letter-spacing: 0.3px;
    }
    nav {
      display: flex;
      gap: 6px;
      overflow-x: auto;
    }
    .nav-btn {
      border: 1px solid transparent;
      background: transparent;
      color: var(--text-muted);
      padding: 8px 14px;
      border-radius: 9px;
      font-size: 14px;
      font-weight: 600;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.15s ease;
    }
    .nav-btn:hover { background: var(--surface-alt); color: var(--text); }
    .nav-btn.active {
      background: var(--primary-soft);
      color: var(--primary);
      border-color: #bfdbfe;
    }
    .meta-stamp {
      font-size: 12px;
      color: var(--text-muted);
      white-space: nowrap;
    }
    /* Main Layout */
    .layout {
      max-width: 1480px;
      margin: 0 auto;
      padding: 20px 24px 60px;
    }
    .view { display: none; }
    .view.active { display: block; }

    /* Stats bar */
    .stats-bar {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
      gap: 12px;
      margin-bottom: 18px;
    }
    .stat-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 14px 16px;
      box-shadow: var(--shadow);
    }
    .stat-label { font-size: 12px; color: var(--text-muted); font-weight: 600; }
    .stat-value { font-size: 24px; font-weight: 800; margin-top: 2px; }

    /* Library grid with sidebar */
    .library-grid {
      display: grid;
      grid-template-columns: 290px 1fr;
      gap: 20px;
      align-items: start;
    }
    .mobile-filter-toggle {
      display: none;
      border: 1px solid var(--border);
      background: var(--surface-alt);
      color: var(--text);
      padding: 6px 11px;
      border-radius: 8px;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
    }
    @media (max-width: 960px) {
      header { height: auto; padding: 10px 14px; flex-wrap: wrap; gap: 8px; }
      .meta-stamp { display: none; }
      nav { width: 100%; padding-bottom: 2px; -webkit-overflow-scrolling: touch; }
      .nav-btn { padding: 7px 11px; font-size: 13px; }
      .layout { padding: 14px 12px 48px; }
      .stats-bar { grid-template-columns: repeat(2, 1fr); gap: 8px; }
      .stat-card { padding: 10px 12px; }
      .stat-value { font-size: 20px; }
      .library-grid { grid-template-columns: 1fr; gap: 12px; }
      .filter-panel { position: static; max-height: none; padding: 12px 14px; }
      .mobile-filter-toggle { display: inline-flex; align-items: center; gap: 4px; }
      .filter-panel.mobile-collapsed #facets-container { display: none; }
      .cards-grid { grid-template-columns: 1fr; }
      .detail-container { padding: 18px 16px; }
      .detail-header h1 { font-size: 20px; }
      #glossary-popover { max-width: calc(100vw - 24px); }
    }
    .filter-panel {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 16px;
      box-shadow: var(--shadow);
      position: sticky;
      top: 78px;
      max-height: calc(100vh - 96px);
      overflow-y: auto;
    }
    .filter-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 12px;
    }
    .filter-header h3 { margin: 0; font-size: 14px; }
    .reset-btn {
      font-size: 12px;
      color: var(--primary);
      background: none;
      border: none;
      cursor: pointer;
      font-weight: 600;
    }
    .search-input {
      width: 100%;
      padding: 9px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 13.5px;
      margin-bottom: 14px;
      outline: none;
    }
    .search-input:focus { border-color: var(--primary); box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12); }
    .facet-group { margin-bottom: 14px; padding-bottom: 12px; border-bottom: 1px solid var(--border); }
    .facet-group:last-child { border-bottom: none; margin-bottom: 0; padding-bottom: 0; }
    .facet-title { font-size: 12px; font-weight: 700; color: var(--text-muted); margin-bottom: 8px; text-transform: uppercase; letter-spacing: 0.4px; }
    .chip-wrap { display: flex; flex-wrap: wrap; gap: 6px; }
    .chip {
      border: 1px solid var(--border);
      background: var(--surface-alt);
      color: var(--text);
      padding: 4px 9px;
      border-radius: 999px;
      font-size: 12px;
      cursor: pointer;
      transition: all 0.12s;
      user-select: none;
    }
    .chip:hover { border-color: #94a3b8; }
    .chip.selected {
      background: var(--primary);
      color: #fff;
      border-color: var(--primary);
      font-weight: 600;
    }

    /* Cards & Detail */
    .cards-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
      gap: 14px;
    }
    .note-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 16px 18px;
      box-shadow: var(--shadow);
      cursor: pointer;
      transition: transform 0.14s ease, box-shadow 0.14s ease, border-color 0.14s ease;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .note-card:hover {
      transform: translateY(-2px);
      box-shadow: var(--shadow-lg);
      border-color: #93c5fd;
    }
    .badge-row { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
    .badge {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 6px;
      font-size: 11.5px;
      font-weight: 700;
    }
    .badge-book { background: var(--book-soft); color: var(--book); }
    .badge-scie { background: var(--primary-soft); color: var(--primary); }
    .badge-conf { background: var(--conf-soft); color: var(--conf); }
    .badge-other { background: var(--surface-alt); color: var(--text-muted); }
    .note-title { font-size: 15.5px; font-weight: 700; line-height: 1.4; margin: 0; }
    .note-meta { font-size: 12.5px; color: var(--text-muted); }
    .note-summary { font-size: 13.5px; color: #334155; margin: 2px 0; }
    .tag-row { display: flex; flex-wrap: wrap; gap: 5px; margin-top: auto; padding-top: 6px; }
    .mini-tag {
      font-size: 11px;
      background: var(--surface-alt);
      color: var(--text-muted);
      padding: 2px 7px;
      border-radius: 5px;
    }

    /* Note Detail Article */
    .detail-container {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 26px 32px;
      box-shadow: var(--shadow);
    }
    .back-btn {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      border: 1px solid var(--border);
      background: var(--surface-alt);
      color: var(--text);
      padding: 6px 12px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      margin-bottom: 16px;
    }
    .back-btn:hover { background: #e2e8f0; }
    .detail-header { border-bottom: 1px solid var(--border); padding-bottom: 16px; margin-bottom: 20px; }
    .detail-header h1 { margin: 8px 0 6px; font-size: 24px; line-height: 1.35; }
    .article-body h2 { margin-top: 28px; font-size: 18px; border-left: 4px solid var(--primary); padding-left: 10px; }
    .article-body h3 { margin-top: 20px; font-size: 15.5px; }
    .article-body blockquote {
      margin: 14px 0;
      padding: 12px 16px;
      background: var(--primary-soft);
      border-left: 4px solid var(--primary);
      border-radius: 0 8px 8px 0;
      color: #1e3a8a;
    }
    .article-body code {
      background: #f1f5f9;
      padding: 2px 5px;
      border-radius: 4px;
      font-size: 0.9em;
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    }
    .article-body pre.code-block {
      background: #0f172a;
      color: #e2e8f0;
      padding: 14px 16px;
      border-radius: 10px;
      overflow-x: auto;
    }
    .article-body pre.code-block code { background: none; color: inherit; padding: 0; }
    .table-wrap { overflow-x: auto; margin: 14px 0; }
    table { width: 100%; border-collapse: collapse; font-size: 13.5px; }
    th, td { border: 1px solid var(--border); padding: 9px 12px; text-align: left; }
    th { background: var(--surface-alt); font-weight: 700; }
    .diagram-card {
      background: #fcfdff;
      border: 1px solid #cbd5e1;
      border-radius: 12px;
      padding: 16px;
      margin: 16px 0;
      text-align: center;
      overflow-x: auto;
    }
    .diagram-card svg { max-width: 100%; height: auto; display: block; margin: 0 auto; }
    .diagram-caption { font-size: 12.5px; color: var(--text-muted); margin: 10px 0 0; font-weight: 600; }
    .task-item { list-style: none; margin-left: -18px; }
    .task-item.done { color: var(--text-muted); text-decoration: line-through; }
    .wiki-link {
      color: var(--primary);
      text-decoration: none;
      font-weight: 600;
      border-bottom: 1px solid #93c5fd;
    }
    .wiki-link:hover { background: var(--primary-soft); }

    /* Related Notes Box */
    .relations-box {
      margin-top: 28px;
      padding: 16px 18px;
      background: var(--surface-alt);
      border-radius: 10px;
      border: 1px solid var(--border);
    }
    .relations-box h3 { margin: 0 0 10px; font-size: 14.5px; }
    .rel-list { display: flex; flex-wrap: wrap; gap: 8px; }
    .rel-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: var(--surface);
      border: 1px solid var(--border);
      padding: 6px 11px;
      border-radius: 8px;
      font-size: 13px;
      cursor: pointer;
    }
    .rel-pill:hover { border-color: var(--primary); color: var(--primary); }

    /* Glossary Interactive Term & Floating Tooltip */
    .glossary-term {
      border-bottom: 1.5px dashed var(--primary);
      color: #1d4ed8;
      font-weight: 600;
      cursor: help;
      padding: 0 1px;
      border-radius: 3px;
      transition: background 0.12s;
    }
    .glossary-term:hover, .glossary-term:focus {
      background: #dbeafe;
      outline: none;
    }
    #glossary-popover {
      position: fixed;
      z-index: 1000;
      max-width: 360px;
      background: #0f172a;
      color: #f8fafc;
      padding: 14px 16px;
      border-radius: 12px;
      box-shadow: 0 16px 36px rgba(15, 23, 42, 0.35);
      font-size: 13px;
      line-height: 1.55;
      display: none;
      pointer-events: auto;
    }
    #glossary-popover .gp-head {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 10px;
      margin-bottom: 4px;
    }
    #glossary-popover .gp-abbr { font-size: 15px; font-weight: 800; color: #60a5fa; }
    #glossary-popover .gp-ko { font-size: 12.5px; color: #cbd5e1; font-weight: 600; }
    #glossary-popover .gp-full { font-size: 13.5px; font-weight: 700; color: #ffffff; margin-bottom: 6px; }
    #glossary-popover .gp-desc { color: #e2e8f0; margin: 0; }
    #glossary-popover .gp-actions {
      margin-top: 10px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-top: 1px solid #334155;
      padding-top: 8px;
    }
    #glossary-popover .gp-btn {
      background: #2563eb;
      color: #fff;
      border: none;
      padding: 4px 10px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
    }
    #glossary-popover .gp-hint { font-size: 11px; color: #94a3b8; }

    /* Block Map (Interactive Lineage Diagram) */
    .map-toolbar {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 14px 16px;
      margin-bottom: 14px;
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      align-items: center;
      justify-content: space-between;
      box-shadow: var(--shadow);
    }
    .map-filters { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
    .map-select {
      padding: 7px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 13px;
      background: var(--surface);
    }
    .legend { display: flex; flex-wrap: wrap; gap: 12px; font-size: 12.5px; color: var(--text-muted); }
    .legend-dot { display: inline-block; width: 11px; height: 11px; border-radius: 3px; margin-right: 5px; vertical-align: middle; }
    .map-canvas-wrap {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      box-shadow: var(--shadow);
      overflow: auto;
      min-height: 520px;
      padding: 12px;
    }
    .graph-node { cursor: pointer; transition: opacity 0.15s; }
    .graph-node:hover rect.node-box { stroke-width: 3; filter: drop-shadow(0 4px 8px rgba(37, 99, 235, 0.22)); }
    .graph-node.dimmed, .graph-edge.dimmed { opacity: 0.2; }

    /* Glossary Grid & Topics/Wishlist */
    .glossary-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
      gap: 12px;
    }
    .glossary-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 14px 16px;
      box-shadow: var(--shadow);
    }
    .two-col {
      display: grid;
      grid-template-columns: 320px 1fr;
      gap: 18px;
      align-items: start;
    }
    @media (max-width: 900px) { .two-col { grid-template-columns: 1fr; } }
    .side-list {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 12px;
      box-shadow: var(--shadow);
      display: flex;
      flex-direction: column;
      gap: 6px;
    }
    .side-item {
      text-align: left;
      border: 1px solid transparent;
      background: transparent;
      padding: 10px 12px;
      border-radius: 8px;
      cursor: pointer;
    }
    .side-item:hover { background: var(--surface-alt); }
    .side-item.active { background: var(--primary-soft); border-color: #bfdbfe; color: var(--primary); font-weight: 700; }
    .empty-state {
      background: var(--surface);
      border: 1px dashed #cbd5e1;
      border-radius: var(--radius);
      padding: 40px 20px;
      text-align: center;
      color: var(--text-muted);
    }

    /* Home View (Book / Paper Structured Browser) */
    .home-toolbar {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 16px;
    }
    .home-switcher {
      display: inline-flex;
      gap: 8px;
      background: var(--surface);
      border: 1px solid var(--border);
      padding: 5px;
      border-radius: 12px;
      box-shadow: var(--shadow);
    }
    .home-tab-btn {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      border: 1px solid transparent;
      background: transparent;
      color: var(--text-muted);
      padding: 9px 18px;
      border-radius: 9px;
      font-size: 14.5px;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.15s ease;
    }
    .home-tab-btn:hover { background: var(--surface-alt); color: var(--text); }
    .home-tab-btn.active-books {
      background: var(--book-soft);
      color: var(--book);
      border-color: #a7f3d0;
    }
    .home-tab-btn.active-papers {
      background: var(--primary-soft);
      color: var(--primary);
      border-color: #bfdbfe;
    }
    .home-tab-count {
      font-size: 12px;
      font-weight: 700;
      padding: 2px 8px;
      border-radius: 999px;
      background: rgba(15, 23, 42, 0.06);
      color: inherit;
    }
    .home-search {
      width: 280px;
      max-width: 100%;
      margin-bottom: 0;
    }
    .home-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .home-row {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 16px 20px;
      box-shadow: var(--shadow);
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      transition: transform 0.13s ease, box-shadow 0.13s ease, border-color 0.13s ease;
    }
    .home-row:hover {
      transform: translateY(-1px);
      box-shadow: var(--shadow-lg);
      border-color: #93c5fd;
    }
    .home-row.book-row:hover { border-color: #6ee7b7; }
    .home-row-main { flex: 1; min-width: 0; }
    .home-row-title {
      font-size: 16px;
      font-weight: 700;
      color: var(--text);
      margin: 4px 0 4px;
      line-height: 1.4;
    }
    .home-row-meta {
      font-size: 13px;
      color: var(--text-muted);
      margin-bottom: 4px;
    }
    .home-row-summary {
      font-size: 13.5px;
      color: #334155;
      margin: 4px 0 0;
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }
    .home-row-right {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-shrink: 0;
    }
    .home-chevron {
      font-size: 18px;
      color: #94a3b8;
      font-weight: 700;
      transition: transform 0.15s ease, color 0.15s ease;
    }
    .home-row:hover .home-chevron { transform: translateX(3px); color: var(--primary); }
    .home-row.book-row:hover .home-chevron { color: var(--book); }
    .home-breadcrumb {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
      margin-bottom: 14px;
      font-size: 13.5px;
      color: var(--text-muted);
    }
    .home-breadcrumb button {
      background: none;
      border: none;
      color: var(--primary);
      font-weight: 600;
      cursor: pointer;
      padding: 0;
      font-size: 13.5px;
    }
    .home-breadcrumb button:hover { text-decoration: underline; }
    .book-banner {
      background: linear-gradient(135deg, #ecfdf5 0%, #f0f9ff 100%);
      border: 1px solid #a7f3d0;
      border-radius: var(--radius);
      padding: 18px 22px;
      margin-bottom: 16px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }
    .book-banner h2 { margin: 0 0 4px; font-size: 20px; color: #065f46; }
    .book-banner-meta { font-size: 13.5px; color: #334155; }
    .chapter-badge {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-width: 64px;
      padding: 6px 10px;
      border-radius: 9px;
      background: var(--book-soft);
      color: var(--book);
      border: 1px solid #a7f3d0;
      font-size: 13px;
      font-weight: 800;
      flex-shrink: 0;
    }
    .chapter-nav-bar {
      display: flex;
      justify-content: space-between;
      gap: 12px;
      margin-top: 24px;
      padding-top: 16px;
      border-top: 1px solid var(--border);
    }
    @media (max-width: 720px) {
      .home-row { flex-direction: column; align-items: flex-start; gap: 10px; padding: 14px 16px; }
      .home-row-right { width: 100%; justify-content: space-between; }
      .home-search { width: 100%; }
      .home-switcher { width: 100%; }
      .home-tab-btn { flex: 1; justify-content: center; padding: 8px 12px; font-size: 13.5px; }
    }
  </style>
</head>
<body>
  <header>
    <div class="brand">
      <span class="brand-badge">edu_ws</span>
      <span>Robotics · Control · AI 지식 베이스</span>
    </div>
    <nav>
      <button class="nav-btn active" data-view="home">홈</button>
      <button class="nav-btn" data-view="library">라이브러리</button>
      <button class="nav-btn" data-view="map">연구 흐름도 (Block Map)</button>
      <button class="nav-btn" data-view="topics">주제별 동향</button>
      <button class="nav-btn" data-view="glossary">용어 사전</button>
      <button class="nav-btn" data-view="wishlist">수집 요청 (Wishlist)</button>
    </nav>
    <div class="meta-stamp" id="built-at"></div>
  </header>

  <main class="layout">
    <!-- 0. Home View (Book / Paper List & Chapter Drilldown) -->
    <section id="view-home" class="view active">
      <div class="stats-bar" id="home-stats-bar"></div>
      <div id="home-main"></div>
    </section>

    <!-- 1. Library View -->
    <section id="view-library" class="view">
      <div class="stats-bar" id="stats-bar"></div>
      <div class="library-grid">
        <aside class="filter-panel mobile-collapsed" id="filter-panel">
          <div class="filter-header">
            <h3>4축 다차원 필터</h3>
            <div style="display:flex;gap:8px;align-items:center;">
              <button class="mobile-filter-toggle" id="toggle-mobile-filters" type="button">필터 펼치기 ▾</button>
              <button class="reset-btn" id="reset-filters">초기화</button>
            </div>
          </div>
          <input type="search" id="search-input" class="search-input" placeholder="제목, 저자, 약어(MPC, RL...) 검색" />
          <div id="facets-container"></div>
        </aside>
        <div id="library-main"></div>
      </div>
    </section>

    <!-- 2. Interactive Block Map View -->
    <section id="view-map" class="view">
      <div class="map-toolbar">
        <div class="map-filters">
          <select id="map-method" class="map-select"><option value="">모든 이론 · 방법론</option></select>
          <select id="map-platform" class="map-select"><option value="">모든 플랫폼</option></select>
          <select id="map-scale" class="map-select"><option value="">모든 시스템 구성</option></select>
          <span style="font-size:12.5px;color:#475569;">블록 클릭 → 상세 노트 이동 · 마우스 오버 → 연결 계보 강조</span>
        </div>
        <div class="legend">
          <span><i class="legend-dot" style="background:#059669;"></i>교재 챕터 (Book)</span>
          <span><i class="legend-dot" style="background:#2563eb;"></i>SCIE 저널</span>
          <span><i class="legend-dot" style="background:#7c3aed;"></i>Top-tier 학회</span>
        </div>
      </div>
      <div class="map-canvas-wrap" id="map-canvas"></div>
    </section>

    <!-- 3. Topic Trends View -->
    <section id="view-topics" class="view">
      <div class="two-col">
        <div class="side-list" id="topics-list"></div>
        <div class="detail-container article-body" id="topic-detail"></div>
      </div>
    </section>

    <!-- 4. Glossary View -->
    <section id="view-glossary" class="view">
      <div style="margin-bottom:14px;display:flex;gap:10px;align-items:center;">
        <input type="search" id="glossary-search" class="search-input" style="max-width:420px;margin:0;" placeholder="약어, 영문 Full Name, 한국어 용어 검색..." />
        <span style="font-size:13px;color:var(--text-muted);">본문 속 점선 밑줄 약어에 마우스를 올리거나 클릭해도 같은 설명이 표시됩니다.</span>
      </div>
      <div class="glossary-grid" id="glossary-grid"></div>
    </section>

    <!-- 5. Wishlist View -->
    <section id="view-wishlist" class="view">
      <div class="two-col">
        <div class="side-list" id="wishlist-nav"></div>
        <div class="detail-container article-body" id="wishlist-detail"></div>
      </div>
    </section>
  </main>

  <div id="glossary-popover" role="tooltip">
    <div class="gp-head">
      <span class="gp-abbr" id="gp-abbr"></span>
      <span class="gp-ko" id="gp-ko"></span>
    </div>
    <div class="gp-full" id="gp-full"></div>
    <p class="gp-desc" id="gp-desc"></p>
    <div class="gp-actions">
      <span class="gp-hint" id="gp-hint">클릭하면 고정됩니다</span>
      <button class="gp-btn" id="gp-filter-btn">관련 노트 찾기</button>
    </div>
  </div>

  <script src="data.js"></script>
  <script>
  (function () {
    const DATA = window.EDU_WS_DATA;
    if (!DATA) {
      document.body.innerHTML = "<p style='padding:24px'>data.js를 불러올 수 없습니다. <code>python3 scripts/build_site.py</code>를 실행해 주세요.</p>";
      return;
    }

    const state = {
      view: "home",
      homeTab: "books",          // "books" | "papers"
      homeSelectedBook: null,    // book_title string or null
      homeSelectedNoteId: null,  // note id when reading inside Home
      homeSearch: "",
      selectedNoteId: null,      // note id when reading inside Library
      selectedTopicIdx: 0,
      selectedWishlistKey: "main",
      search: "",
      typeFilter: "",
      tierFilter: "",
      facets: { method: new Set(), platform: new Set(), system_scale: new Set(), task: new Set() },
      pinnedTerm: null,
    };

    const noteById = Object.fromEntries(DATA.notes.map(n => [n.id, n]));
    document.getElementById("built-at").textContent = "최근 빌드: " + DATA.built_at;

    function extractChapterNum(note) {
      const ch = String(note.chapter || note.title || "");
      const m = ch.match(/(\d+)/);
      return m ? parseInt(m[1], 10) : 999;
    }

    function getGroupedBooks() {
      const map = new Map();
      DATA.notes.filter(n => n.type === "book_chapter").forEach(n => {
        const key = n.book_title || "기타 교재";
        if (!map.has(key)) {
          map.set(key, {
            book_title: key,
            authors: n.authors || [],
            year: n.year || "",
            venue: n.venue || "",
            chapters: [],
            methods: new Set(),
          });
        }
        const entry = map.get(key);
        entry.chapters.push(n);
        (n.method || []).forEach(m => entry.methods.add(m));
      });
      const books = Array.from(map.values());
      books.forEach(b => {
        b.chapters.sort((a, c) => extractChapterNum(a) - extractChapterNum(c));
      });
      books.sort((a, b) => (b.year || 0) - (a.year || 0) || a.book_title.localeCompare(b.book_title));
      return books;
    }

    function axisLabel(axis, key) {
      const vals = DATA.taxonomy[axis]?.values || {};
      return vals[key]?.label_ko || key;
    }

    function tierBadge(note) {
      if (note.type === "book_chapter") return '<span class="badge badge-book">교재 챕터</span>';
      if ((note.venue_tier || "").startsWith("SCIE")) return `<span class="badge badge-scie">${escapeHtml(note.venue)} · ${escapeHtml(note.venue_tier)}</span>`;
      if (note.venue_tier === "Top-Conf") return `<span class="badge badge-conf">${escapeHtml(note.venue)} · Top-tier</span>`;
      return `<span class="badge badge-other">${escapeHtml(note.venue || "Paper")}</span>`;
    }

    function escapeHtml(s) {
      return String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
    }

    function renderMath(el) {
      if (window.renderMathInElement) {
        try {
          window.renderMathInElement(el, {
            delimiters: [
              { left: "\\[", right: "\\]", display: true },
              { left: "\\(", right: "\\)", display: false },
            ],
            throwOnError: false,
          });
        } catch (_) {}
      }
    }

    // Navigation
    function switchView(viewName) {
      state.view = viewName;
      document.querySelectorAll(".nav-btn").forEach(b => b.classList.toggle("active", b.dataset.view === viewName));
      document.querySelectorAll(".view").forEach(v => v.classList.toggle("active", v.id === "view-" + viewName));
      if (viewName === "home") renderHome();
      if (viewName === "map") renderBlockMap();
      if (viewName === "topics") renderTopics();
      if (viewName === "glossary") renderGlossary();
      if (viewName === "wishlist") renderWishlist();
      if (viewName === "library") renderLibraryMain();
    }

    document.querySelectorAll(".nav-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        if (btn.dataset.view === "home") {
          state.homeSelectedNoteId = null;
          state.homeSelectedBook = null;
        }
        if (btn.dataset.view === "library") state.selectedNoteId = null;
        switchView(btn.dataset.view);
      });
    });

    // Stats bar (shared for Home & Library)
    function renderStats() {
      const groupedBooks = getGroupedBooks();
      const chapters = DATA.notes.filter(n => n.type === "book_chapter").length;
      const papers = DATA.notes.filter(n => n.type === "paper").length;
      const scieTop = DATA.notes.filter(n => (n.venue_tier || "").startsWith("SCIE") || n.venue_tier === "Top-Conf").length;
      const statsHtml = `
        <div class="stat-card"><div class="stat-label">전체 정리 노트</div><div class="stat-value">${DATA.notes.length}</div></div>
        <div class="stat-card"><div class="stat-label">정리 교재</div><div class="stat-value" style="color:var(--book)">${groupedBooks.length}권 <span style="font-size:13px;color:var(--text-muted)">(${chapters} 챕터)</span></div></div>
        <div class="stat-card"><div class="stat-label">SCIE · Top-tier 논문</div><div class="stat-value" style="color:var(--primary)">${scieTop} <span style="font-size:13px;color:var(--text-muted)">/ ${papers}</span></div></div>
        <div class="stat-card"><div class="stat-label">주제별 동향</div><div class="stat-value" style="color:var(--conf)">${DATA.topics.length}</div></div>
        <div class="stat-card"><div class="stat-label">등록 약어 (툴팁)</div><div class="stat-value" style="color:var(--amber)">${Object.keys(DATA.glossary).length}</div></div>
      `;
      const homeStats = document.getElementById("home-stats-bar");
      const libStats = document.getElementById("stats-bar");
      if (homeStats) homeStats.innerHTML = statsHtml;
      if (libStats) libStats.innerHTML = statsHtml;
    }

    // Shared Note Detail Renderer (used by both Home & Library)
    function renderNoteDetail(container, noteId, options) {
      const n = noteById[noteId];
      if (!n) return;
      const backLabel = (options && options.backLabel) || "← 목록으로 돌아가기";
      const onBack = (options && options.onBack) || (() => {});
      const breadcrumbHtml = (options && options.breadcrumbHtml) || "";
      const parents = (n.relations || []).filter(r => noteById[r.target]);
      const children = n.cited_by_local || [];
      const tags = [
        ...(n.method || []).map(k => axisLabel("method", k)),
        ...(n.platform || []).map(k => axisLabel("platform", k)),
        ...(n.system_scale || []).map(k => axisLabel("system_scale", k)),
        ...(n.task || []).map(k => axisLabel("task", k)),
      ];

      // Prev / Next chapter buttons when reading a book chapter
      let chapterNavHtml = "";
      if (n.type === "book_chapter" && n.book_title) {
        const book = getGroupedBooks().find(b => b.book_title === n.book_title);
        if (book) {
          const idx = book.chapters.findIndex(c => c.id === n.id);
          const prev = idx > 0 ? book.chapters[idx - 1] : null;
          const next = idx >= 0 && idx < book.chapters.length - 1 ? book.chapters[idx + 1] : null;
          if (prev || next) {
            chapterNavHtml = `
              <div class="chapter-nav-bar">
                <div>${prev ? `<button class="back-btn" style="margin:0" data-open="${escapeHtml(prev.id)}">← ${escapeHtml(prev.chapter || "이전 챕터")}</button>` : ""}</div>
                <div>${next ? `<button class="back-btn" style="margin:0" data-open="${escapeHtml(next.id)}">${escapeHtml(next.chapter || "다음 챕터")} →</button>` : ""}</div>
              </div>
            `;
          }
        }
      }

      container.innerHTML = `
        ${breadcrumbHtml}
        <div class="detail-container">
          <button class="back-btn" id="detail-back-btn">${escapeHtml(backLabel)}</button>
          <div class="detail-header">
            <div class="badge-row">
              ${tierBadge(n)}
              ${n.year ? `<span class="badge badge-other">${n.year}</span>` : ""}
              ${n.book_title ? `<span class="badge badge-book">${escapeHtml(n.book_title)}</span>` : ""}
            </div>
            <h1>${escapeHtml(n.title)}</h1>
            <div class="note-meta">
              ${(n.authors || []).join(", ")}
              ${n.doi ? ` · DOI: <a href="https://doi.org/${escapeHtml(n.doi)}" target="_blank">${escapeHtml(n.doi)}</a>` : ""}
              · 파일: <code>${escapeHtml(n.source_file)}</code>
            </div>
            <div class="tag-row" style="margin-top:10px;">
              ${tags.map(t => `<span class="mini-tag">${escapeHtml(t)}</span>`).join("")}
            </div>
          </div>
          <div class="article-body">${n.html}</div>
          ${(parents.length || children.length) ? `
            <div class="relations-box">
              <h3>연관 이론 · 선행/후속 연구 연결</h3>
              ${parents.length ? `<div style="margin-bottom:8px;font-size:12.5px;color:var(--text-muted);font-weight:600;">기반 · 선행 이론</div>
                <div class="rel-list" style="margin-bottom:12px;">
                  ${parents.map(r => `<button class="rel-pill" data-open="${escapeHtml(r.target)}">← [${escapeHtml(r.label || r.type)}] ${escapeHtml(noteById[r.target].title)}</button>`).join("")}
                </div>` : ""}
              ${children.length ? `<div style="margin-bottom:8px;font-size:12.5px;color:var(--text-muted);font-weight:600;">이 이론을 확장 · 적용한 후속 연구</div>
                <div class="rel-list">
                  ${children.map(c => `<button class="rel-pill" data-open="${escapeHtml(c.id)}">→ [${escapeHtml(c.label || c.type)}] ${escapeHtml(c.title)} (${c.year || ""})</button>`).join("")}
                </div>` : ""}
            </div>
          ` : ""}
          ${chapterNavHtml}
        </div>
      `;
      const backBtn = container.querySelector("#detail-back-btn");
      if (backBtn) backBtn.addEventListener("click", onBack);
      container.querySelectorAll("[data-open]").forEach(el => {
        el.addEventListener("click", () => openNote(el.dataset.open, state.view));
      });
      container.querySelectorAll(".wiki-link").forEach(el => {
        el.addEventListener("click", (e) => {
          e.preventDefault();
          openNote(el.dataset.noteId, state.view);
        });
      });
      renderMath(container);
    }

    // 0. Home View (Book / Paper Switcher & Chapter Drilldown)
    function renderHome() {
      const container = document.getElementById("home-main");
      const books = getGroupedBooks();
      const papers = DATA.notes
        .filter(n => n.type === "paper")
        .sort((a, b) => (b.year || 0) - (a.year || 0) || a.title.localeCompare(b.title));
      const totalChapters = books.reduce((acc, b) => acc + b.chapters.length, 0);

      // If a note is open inside Home
      if (state.homeSelectedNoteId && noteById[state.homeSelectedNoteId]) {
        const n = noteById[state.homeSelectedNoteId];
        const isBook = n.type === "book_chapter";
        const backLabel = isBook ? `← ${n.book_title || "교재"} 챕터 목록으로` : "← 논문 목록으로";
        const breadcrumbHtml = isBook
          ? `<div class="home-breadcrumb">
               <button type="button" data-bc="books">홈 · 교재</button>
               <span>›</span>
               <button type="button" data-bc="book">${escapeHtml(n.book_title || "")}</button>
               <span>›</span>
               <span>${escapeHtml(n.chapter || n.title)}</span>
             </div>`
          : `<div class="home-breadcrumb">
               <button type="button" data-bc="papers">홈 · 논문</button>
               <span>›</span>
               <span>${escapeHtml(n.title)}</span>
             </div>`;
        renderNoteDetail(container, state.homeSelectedNoteId, {
          backLabel,
          breadcrumbHtml,
          onBack: () => {
            state.homeSelectedNoteId = null;
            if (isBook && n.book_title) {
              state.homeTab = "books";
              state.homeSelectedBook = n.book_title;
            } else {
              state.homeTab = "papers";
            }
            renderHome();
          },
        });
        container.querySelectorAll("[data-bc]").forEach(btn => {
          btn.addEventListener("click", () => {
            state.homeSelectedNoteId = null;
            if (btn.dataset.bc === "books") {
              state.homeTab = "books";
              state.homeSelectedBook = null;
            } else if (btn.dataset.bc === "book") {
              state.homeTab = "books";
              state.homeSelectedBook = n.book_title || null;
            } else if (btn.dataset.bc === "papers") {
              state.homeTab = "papers";
              state.homeSelectedBook = null;
            }
            renderHome();
          });
        });
        return;
      }

      const toolbarHtml = `
        <div class="home-toolbar">
          <div class="home-switcher" role="tablist">
            <button type="button" class="home-tab-btn ${state.homeTab === "books" ? "active-books" : ""}" data-home-tab="books">
              📚 Book (교재) <span class="home-tab-count">${books.length}권 · ${totalChapters}챕터</span>
            </button>
            <button type="button" class="home-tab-btn ${state.homeTab === "papers" ? "active-papers" : ""}" data-home-tab="papers">
              📄 Paper (논문) <span class="home-tab-count">${papers.length}편</span>
            </button>
          </div>
          <input type="search" id="home-search-input" class="search-input home-search" value="${escapeHtml(state.homeSearch)}" placeholder="${state.homeTab === "books" ? (state.homeSelectedBook ? "챕터 제목·키워드 검색..." : "교재 제목·저자 검색...") : "논문 제목·저자·저널 검색..."}" />
        </div>
      `;

      const q = state.homeSearch.trim().toLowerCase();
      let bodyHtml = "";

      if (state.homeTab === "books") {
        if (state.homeSelectedBook) {
          const book = books.find(b => b.book_title === state.homeSelectedBook);
          if (!book) {
            state.homeSelectedBook = null;
            renderHome();
            return;
          }
          const filteredChapters = book.chapters.filter(c => {
            if (!q) return true;
            return (c.title + " " + (c.chapter || "") + " " + (c.summary || "") + " " + (c.keywords || []).join(" ")).toLowerCase().includes(q);
          });
          bodyHtml = `
            <div class="home-breadcrumb">
              <button type="button" id="home-back-to-books">← 전체 교재 목록</button>
              <span>›</span>
              <strong>${escapeHtml(book.book_title)}</strong>
            </div>
            <div class="book-banner">
              <div>
                <h2>${escapeHtml(book.book_title)}</h2>
                <div class="book-banner-meta">${escapeHtml(book.authors.join(", "))}${book.venue ? " · " + escapeHtml(book.venue) : ""}${book.year ? " (" + book.year + ")" : ""}</div>
              </div>
              <span class="badge badge-book" style="font-size:13px;padding:6px 12px;">총 ${book.chapters.length}개 챕터</span>
            </div>
            ${filteredChapters.length ? `<div class="home-list">` + filteredChapters.map(c => {
              const tags = (c.method || []).map(k => axisLabel("method", k));
              return `
                <div class="home-row book-row" data-home-note="${escapeHtml(c.id)}">
                  <span class="chapter-badge">${escapeHtml(c.chapter || "Ch.")}</span>
                  <div class="home-row-main">
                    <div class="home-row-title">${escapeHtml(c.title)}</div>
                    <p class="home-row-summary">${escapeHtml(c.summary || "")}</p>
                  </div>
                  <div class="home-row-right">
                    <div class="tag-row" style="margin:0;padding:0;">
                      ${tags.slice(0, 2).map(t => `<span class="mini-tag">${escapeHtml(t)}</span>`).join("")}
                    </div>
                    <span class="home-chevron">→</span>
                  </div>
                </div>
              `;
            }).join("") + `</div>` : `<div class="empty-state">검색어와 일치하는 챕터가 없습니다.</div>`}
          `;
        } else {
          const filteredBooks = books.filter(b => {
            if (!q) return true;
            return (b.book_title + " " + b.authors.join(" ") + " " + b.venue + " " + b.chapters.map(c => c.title).join(" ")).toLowerCase().includes(q);
          });
          bodyHtml = filteredBooks.length
            ? `<div class="home-list">` + filteredBooks.map(b => {
                const tags = Array.from(b.methods).map(k => axisLabel("method", k));
                return `
                  <div class="home-row book-row" data-home-book="${escapeHtml(b.book_title)}">
                    <div class="home-row-main">
                      <div class="badge-row">
                        <span class="badge badge-book">교재 (Book)</span>
                        ${b.year ? `<span class="badge badge-other">${b.year}</span>` : ""}
                        ${b.venue ? `<span class="badge badge-other">${escapeHtml(b.venue)}</span>` : ""}
                      </div>
                      <div class="home-row-title">${escapeHtml(b.book_title)}</div>
                      <div class="home-row-meta">${escapeHtml(b.authors.join(", "))}</div>
                      <div class="tag-row" style="padding-top:4px;">
                        ${tags.slice(0, 5).map(t => `<span class="mini-tag">${escapeHtml(t)}</span>`).join("")}
                      </div>
                    </div>
                    <div class="home-row-right">
                      <span class="badge badge-book" style="font-size:12.5px;padding:5px 11px;">${b.chapters.length} 챕터 보기</span>
                      <span class="home-chevron">→</span>
                    </div>
                  </div>
                `;
              }).join("") + `</div>`
            : `<div class="empty-state">검색어와 일치하는 교재가 없습니다.</div>`;
        }
      } else {
        const filteredPapers = papers.filter(p => {
          if (!q) return true;
          return (p.title + " " + (p.authors || []).join(" ") + " " + (p.venue || "") + " " + (p.summary || "") + " " + (p.keywords || []).join(" ")).toLowerCase().includes(q);
        });
        bodyHtml = filteredPapers.length
          ? `<div class="home-list">` + filteredPapers.map(p => {
              const tags = [
                ...(p.method || []).map(k => axisLabel("method", k)),
                ...(p.platform || []).map(k => axisLabel("platform", k)),
              ];
              return `
                <div class="home-row" data-home-note="${escapeHtml(p.id)}">
                  <div class="home-row-main">
                    <div class="badge-row">
                      ${tierBadge(p)}
                      ${p.year ? `<span class="badge badge-other">${p.year}</span>` : ""}
                    </div>
                    <div class="home-row-title">${escapeHtml(p.title)}</div>
                    <div class="home-row-meta">${escapeHtml((p.authors || []).slice(0, 4).join(", "))}${(p.authors || []).length > 4 ? " 외" : ""}</div>
                    <p class="home-row-summary">${escapeHtml(p.summary || "")}</p>
                    <div class="tag-row" style="padding-top:6px;">
                      ${tags.slice(0, 5).map(t => `<span class="mini-tag">${escapeHtml(t)}</span>`).join("")}
                    </div>
                  </div>
                  <div class="home-row-right">
                    <span class="home-chevron">→</span>
                  </div>
                </div>
              `;
            }).join("") + `</div>`
          : `<div class="empty-state">검색어와 일치하는 논문이 없습니다.</div>`;
      }

      container.innerHTML = toolbarHtml + bodyHtml;

      container.querySelectorAll("[data-home-tab]").forEach(btn => {
        btn.addEventListener("click", () => {
          state.homeTab = btn.dataset.homeTab;
          state.homeSelectedBook = null;
          state.homeSelectedNoteId = null;
          state.homeSearch = "";
          renderHome();
        });
      });

      const searchEl = container.querySelector("#home-search-input");
      if (searchEl) {
        searchEl.addEventListener("input", (e) => {
          const pos = e.target.selectionStart;
          state.homeSearch = e.target.value;
          renderHome();
          const nextInput = document.getElementById("home-search-input");
          if (nextInput) {
            nextInput.focus();
            nextInput.setSelectionRange(pos, pos);
          }
        });
      }

      const backBooksBtn = container.querySelector("#home-back-to-books");
      if (backBooksBtn) {
        backBooksBtn.addEventListener("click", () => {
          state.homeSelectedBook = null;
          state.homeSearch = "";
          renderHome();
        });
      }

      container.querySelectorAll("[data-home-book]").forEach(row => {
        row.addEventListener("click", () => {
          state.homeSelectedBook = row.dataset.homeBook;
          state.homeSearch = "";
          renderHome();
          window.scrollTo({ top: 0, behavior: "smooth" });
        });
      });

      container.querySelectorAll("[data-home-note]").forEach(row => {
        row.addEventListener("click", () => {
          openNote(row.dataset.homeNote, "home");
        });
      });
    }

    // Facets Sidebar
    function renderFacets() {
      const container = document.getElementById("facets-container");
      let html = `
        <div class="facet-group">
          <div class="facet-title">자료 유형</div>
          <div class="chip-wrap">
            <span class="chip ${state.typeFilter === "" ? "selected" : ""}" data-type="">전체</span>
            <span class="chip ${state.typeFilter === "book_chapter" ? "selected" : ""}" data-type="book_chapter">교재 챕터</span>
            <span class="chip ${state.typeFilter === "paper" ? "selected" : ""}" data-type="paper">논문</span>
          </div>
        </div>
        <div class="facet-group">
          <div class="facet-title">저널 / 학회 등급</div>
          <div class="chip-wrap">
            <span class="chip ${state.tierFilter === "" ? "selected" : ""}" data-tier="">전체</span>
            <span class="chip ${state.tierFilter === "SCIE" ? "selected" : ""}" data-tier="SCIE">SCIE 저널</span>
            <span class="chip ${state.tierFilter === "Top-Conf" ? "selected" : ""}" data-tier="Top-Conf">Top-tier 학회</span>
            <span class="chip ${state.tierFilter === "Book" ? "selected" : ""}" data-tier="Book">교재</span>
          </div>
        </div>
      `;
      for (const axisKey of ["method", "platform", "system_scale", "task"]) {
        const axis = DATA.taxonomy[axisKey];
        if (!axis) continue;
        html += `<div class="facet-group"><div class="facet-title">${escapeHtml(axis.label_ko)}</div><div class="chip-wrap">`;
        for (const [valKey, valObj] of Object.entries(axis.values || {})) {
          const sel = state.facets[axisKey].has(valKey) ? "selected" : "";
          html += `<span class="chip ${sel}" data-axis="${axisKey}" data-val="${valKey}">${escapeHtml(valObj.label_ko)}</span>`;
        }
        html += `</div></div>`;
      }
      container.innerHTML = html;

      container.querySelectorAll(".chip[data-type]").forEach(el => {
        el.addEventListener("click", () => {
          state.typeFilter = el.dataset.type;
          state.selectedNoteId = null;
          renderFacets();
          renderLibraryMain();
        });
      });
      container.querySelectorAll(".chip[data-tier]").forEach(el => {
        el.addEventListener("click", () => {
          state.tierFilter = el.dataset.tier;
          state.selectedNoteId = null;
          renderFacets();
          renderLibraryMain();
        });
      });
      container.querySelectorAll(".chip[data-axis]").forEach(el => {
        el.addEventListener("click", () => {
          const set = state.facets[el.dataset.axis];
          if (set.has(el.dataset.val)) set.delete(el.dataset.val);
          else set.add(el.dataset.val);
          state.selectedNoteId = null;
          renderFacets();
          renderLibraryMain();
        });
      });
    }

    function filteredNotes() {
      const q = state.search.trim().toLowerCase();
      return DATA.notes.filter(n => {
        if (state.typeFilter && n.type !== state.typeFilter) return false;
        if (state.tierFilter) {
          if (state.tierFilter === "SCIE" && !(n.venue_tier || "").startsWith("SCIE")) return false;
          if (state.tierFilter === "Top-Conf" && n.venue_tier !== "Top-Conf") return false;
          if (state.tierFilter === "Book" && n.type !== "book_chapter") return false;
        }
        for (const axis of ["method", "platform", "system_scale", "task"]) {
          const sel = state.facets[axis];
          if (sel.size > 0) {
            const vals = n[axis] || [];
            if (!vals.some(v => sel.has(v))) return false;
          }
        }
        if (q && !(n.search_text || "").includes(q)) return false;
        return true;
      }).sort((a, b) => (b.year || 0) - (a.year || 0));
    }

    function openNote(noteId, targetView) {
      if (!noteById[noteId]) return;
      const dest = targetView || (state.view === "home" ? "home" : "library");
      if (dest === "home") {
        const n = noteById[noteId];
        state.homeSelectedNoteId = noteId;
        if (n.type === "book_chapter" && n.book_title) {
          state.homeTab = "books";
          state.homeSelectedBook = n.book_title;
        } else {
          state.homeTab = "papers";
        }
        switchView("home");
      } else {
        state.selectedNoteId = noteId;
        switchView("library");
      }
      window.scrollTo({ top: 0, behavior: "smooth" });
    }

    function renderLibraryMain() {
      const container = document.getElementById("library-main");
      if (state.selectedNoteId && noteById[state.selectedNoteId]) {
        renderNoteDetail(container, state.selectedNoteId, {
          backLabel: "← 목록으로 돌아가기",
          onBack: () => {
            state.selectedNoteId = null;
            renderLibraryMain();
          },
        });
        return;
      }

      const list = filteredNotes();
      if (!list.length) {
        container.innerHTML = `<div class="empty-state">조건에 맞는 노트가 없습니다. 필터를 초기화하거나 새 PDF를 <code>inbox/</code>에 추가해 보세요.</div>`;
        return;
      }
      container.innerHTML = `<div class="cards-grid">` + list.map(n => {
        const tags = [
          ...(n.method || []).map(k => axisLabel("method", k)),
          ...(n.platform || []).map(k => axisLabel("platform", k)),
          ...(n.system_scale || []).map(k => axisLabel("system_scale", k)),
        ];
        return `
          <article class="note-card" data-id="${escapeHtml(n.id)}">
            <div class="badge-row">
              ${tierBadge(n)}
              ${n.year ? `<span class="badge badge-other">${n.year}</span>` : ""}
            </div>
            <h2 class="note-title">${escapeHtml(n.title)}</h2>
            <div class="note-meta">${escapeHtml((n.authors || []).slice(0, 3).join(", "))}${(n.authors || []).length > 3 ? " 외" : ""}</div>
            <p class="note-summary">${escapeHtml(n.summary || "")}</p>
            <div class="tag-row">
              ${tags.slice(0, 5).map(t => `<span class="mini-tag">${escapeHtml(t)}</span>`).join("")}
            </div>
          </article>
        `;
      }).join("") + `</div>`;

      container.querySelectorAll(".note-card").forEach(card => {
        card.addEventListener("click", () => openNote(card.dataset.id));
      });
    }

    document.getElementById("search-input").addEventListener("input", (e) => {
      state.search = e.target.value;
      state.selectedNoteId = null;
      renderLibraryMain();
    });

    document.getElementById("reset-filters").addEventListener("click", () => {
      state.search = "";
      state.typeFilter = "";
      state.tierFilter = "";
      Object.values(state.facets).forEach(s => s.clear());
      document.getElementById("search-input").value = "";
      state.selectedNoteId = null;
      renderFacets();
      renderLibraryMain();
    });

    // 2. Interactive Block Map (Layered SVG Lineage Diagram)
    function initMapSelectors() {
      const fillSelect = (id, axisKey) => {
        const sel = document.getElementById(id);
        const vals = DATA.taxonomy[axisKey]?.values || {};
        for (const [k, v] of Object.entries(vals)) {
          const opt = document.createElement("option");
          opt.value = k;
          opt.textContent = v.label_ko;
          sel.appendChild(opt);
        }
        sel.addEventListener("change", renderBlockMap);
      };
      fillSelect("map-method", "method");
      fillSelect("map-platform", "platform");
      fillSelect("map-scale", "system_scale");
    }

    function renderBlockMap() {
      const fMethod = document.getElementById("map-method").value;
      const fPlatform = document.getElementById("map-platform").value;
      const fScale = document.getElementById("map-scale").value;

      const nodes = DATA.notes.filter(n => {
        if (fMethod && !(n.method || []).includes(fMethod)) return false;
        if (fPlatform && !(n.platform || []).includes(fPlatform)) return false;
        if (fScale && !(n.system_scale || []).includes(fScale)) return false;
        return true;
      });

      const canvas = document.getElementById("map-canvas");
      if (!nodes.length) {
        canvas.innerHTML = `<div class="empty-state">선택한 필터 조건에 해당하는 연구 흐름 노드가 없습니다.</div>`;
        return;
      }

      const nodeSet = new Set(nodes.map(n => n.id));
      const edges = DATA.edges.filter(e => nodeSet.has(e.source) && nodeSet.has(e.target));

      // Compute topological / chronological layer (books first, then by dependency depth & year)
      const inDeg = Object.fromEntries(nodes.map(n => [n.id, 0]));
      const adj = Object.fromEntries(nodes.map(n => [n.id, []]));
      edges.forEach(e => {
        adj[e.source].push(e.target);
        inDeg[e.target] = (inDeg[e.target] || 0) + 1;
      });

      const layer = {};
      nodes.forEach(n => { layer[n.id] = n.type === "book_chapter" ? 0 : 1; });
      // Relax edges to push descendants to the right
      for (let step = 0; step < nodes.length; step++) {
        edges.forEach(e => {
          if (layer[e.target] <= layer[e.source]) {
            layer[e.target] = layer[e.source] + 1;
          }
        });
      }

      const columns = {};
      nodes.forEach(n => {
        const col = layer[n.id];
        if (!columns[col]) columns[col] = [];
        columns[col].push(n);
      });
      const colKeys = Object.keys(columns).map(Number).sort((a, b) => a - b);
      colKeys.forEach(c => columns[c].sort((a, b) => (a.year || 0) - (b.year || 0)));

      const boxW = 240, boxH = 92, colGap = 110, rowGap = 36, padX = 40, padY = 56;
      const maxRows = Math.max(...colKeys.map(c => columns[c].length));
      const svgW = Math.max(920, padX * 2 + colKeys.length * boxW + Math.max(0, colKeys.length - 1) * colGap);
      const svgH = Math.max(460, padY * 2 + maxRows * boxH + Math.max(0, maxRows - 1) * rowGap);

      const pos = {};
      colKeys.forEach((c, cIdx) => {
        const list = columns[c];
        const totalH = list.length * boxH + (list.length - 1) * rowGap;
        const startY = (svgH - totalH) / 2;
        list.forEach((n, rIdx) => {
          pos[n.id] = { x: padX + cIdx * (boxW + colGap), y: startY + rIdx * (boxH + rowGap) };
        });
      });

      const colTitles = colKeys.map((c, idx) => {
        const label = c === 0 ? "교과서 · 이론 기반" : (idx === colKeys.length - 1 && c > 1 ? "최신 확장 · 발전" : `연구 발전 단계 ${c}`);
        const x = padX + idx * (boxW + colGap) + boxW / 2;
        return `<text x="${x}" y="28" text-anchor="middle" font-size="12.5" font-weight="700" fill="#64748b">${label}</text>`;
      }).join("");

      const edgeSvg = edges.map((e, idx) => {
        const s = pos[e.source], t = pos[e.target];
        const x1 = s.x + boxW, y1 = s.y + boxH / 2;
        const x2 = t.x, y2 = t.y + boxH / 2;
        const cx = (x1 + x2) / 2;
        const pathD = `M ${x1} ${y1} C ${cx} ${y1}, ${cx} ${y2}, ${x2} ${y2}`;
        const mx = (x1 + x2) / 2, my = (y1 + y2) / 2 - 7;
        return `
          <g class="graph-edge" data-src="${escapeHtml(e.source)}" data-dst="${escapeHtml(e.target)}">
            <path d="${pathD}" fill="none" stroke="#94a3b8" stroke-width="2" marker-end="url(#arrow)" />
            <rect x="${mx - 36}" y="${my - 11}" width="72" height="18" rx="5" fill="#f8fafc" stroke="#e2e8f0" />
            <text x="${mx}" y="${my + 2}" text-anchor="middle" font-size="10.5" font-weight="600" fill="#475569">${escapeHtml(e.label || e.type)}</text>
          </g>
        `;
      }).join("");

      const nodeSvg = nodes.map(n => {
        const p = pos[n.id];
        let fill = "#eff6ff", stroke = "#2563eb", headColor = "#1e3a8a";
        if (n.type === "book_chapter") { fill = "#ecfdf5"; stroke = "#059669"; headColor = "#065f46"; }
        else if (n.venue_tier === "Top-Conf") { fill = "#f5f3ff"; stroke = "#7c3aed"; headColor = "#4c1d95"; }
        const shortTitle = n.title.length > 34 ? n.title.slice(0, 33) + "…" : n.title;
        const sub = `${n.venue || ""} ${n.year ? "· " + n.year : ""}`;
        const scaleTag = (n.system_scale || []).map(k => axisLabel("system_scale", k)).join(", ");
        return `
          <g class="graph-node" data-id="${escapeHtml(n.id)}" transform="translate(${p.x}, ${p.y})">
            <rect class="node-box" width="${boxW}" height="${boxH}" rx="12" fill="${fill}" stroke="${stroke}" stroke-width="2" />
            <text x="14" y="24" font-size="11" font-weight="700" fill="${stroke}">${escapeHtml(sub)}</text>
            <text x="14" y="47" font-size="13" font-weight="700" fill="${headColor}">${escapeHtml(shortTitle)}</text>
            <text x="14" y="72" font-size="11" fill="#475569">${escapeHtml(scaleTag.slice(0, 34))}</text>
          </g>
        `;
      }).join("");

      canvas.innerHTML = `
        <svg width="${svgW}" height="${svgH}" viewBox="0 0 ${svgW} ${svgH}" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
              <path d="M 0 1 L 10 5 L 0 9 z" fill="#64748b" />
            </marker>
          </defs>
          ${colTitles}
          ${edgeSvg}
          ${nodeSvg}
        </svg>
      `;

      // Hover highlight & click-to-open
      const allNodes = canvas.querySelectorAll(".graph-node");
      const allEdges = canvas.querySelectorAll(".graph-edge");
      allNodes.forEach(g => {
        const nid = g.dataset.id;
        g.addEventListener("click", () => openNote(nid));
        g.addEventListener("mouseenter", () => {
          const connected = new Set([nid]);
          edges.forEach(e => {
            if (e.source === nid) connected.add(e.target);
            if (e.target === nid) connected.add(e.source);
          });
          allNodes.forEach(x => x.classList.toggle("dimmed", !connected.has(x.dataset.id)));
          allEdges.forEach(x => x.classList.toggle("dimmed", x.dataset.src !== nid && x.dataset.dst !== nid));
        });
        g.addEventListener("mouseleave", () => {
          allNodes.forEach(x => x.classList.remove("dimmed"));
          allEdges.forEach(x => x.classList.remove("dimmed"));
        });
      });
    }

    // 3. Topics View
    function renderTopics() {
      const listEl = document.getElementById("topics-list");
      const detailEl = document.getElementById("topic-detail");
      if (!DATA.topics.length) {
        listEl.innerHTML = `<div style="padding:12px;color:var(--text-muted)">등록된 동향 문서가 없습니다.</div>`;
        detailEl.innerHTML = `<div class="empty-state"><code>topics/</code>에 주제별 동향 리포트가 추가되면 이곳에 표시됩니다.</div>`;
        return;
      }
      listEl.innerHTML = DATA.topics.map((t, idx) => `
        <button class="side-item ${idx === state.selectedTopicIdx ? "active" : ""}" data-tidx="${idx}">
          <div>${escapeHtml(t.title)}</div>
          <div style="font-size:11.5px;color:var(--text-muted);margin-top:2px;">업데이트: ${escapeHtml(t.updated || "-")}</div>
        </button>
      `).join("");
      listEl.querySelectorAll("[data-tidx]").forEach(btn => {
        btn.addEventListener("click", () => {
          state.selectedTopicIdx = Number(btn.dataset.tidx);
          renderTopics();
        });
      });
      const t = DATA.topics[state.selectedTopicIdx];
      detailEl.innerHTML = `<h1>${escapeHtml(t.title)}</h1><p style="color:var(--text-muted)">${escapeHtml(t.summary || "")}</p>${t.html}`;
      detailEl.querySelectorAll(".wiki-link").forEach(el => {
        el.addEventListener("click", e => { e.preventDefault(); openNote(el.dataset.noteId); });
      });
      renderMath(detailEl);
    }

    // 4. Glossary View
    function renderGlossary() {
      const q = (document.getElementById("glossary-search").value || "").trim().toLowerCase();
      const entries = Object.entries(DATA.glossary).filter(([abbr, info]) => {
        if (!q) return true;
        return (abbr + " " + (info.full || "") + " " + (info.ko || "") + " " + (info.desc || "")).toLowerCase().includes(q);
      });
      document.getElementById("glossary-grid").innerHTML = entries.map(([abbr, info]) => `
        <div class="glossary-card">
          <div style="display:flex;justify-content:space-between;align-items:baseline;gap:8px;">
            <strong style="font-size:16px;color:var(--primary)">${escapeHtml(abbr)}</strong>
            <span class="mini-tag">${escapeHtml(info.ko || "")}</span>
          </div>
          <div style="font-size:13px;font-weight:600;margin:4px 0 6px;">${escapeHtml(info.full || "")}</div>
          <div style="font-size:13px;color:#475569;">${escapeHtml(info.desc || "")}</div>
        </div>
      `).join("");
    }
    document.getElementById("glossary-search").addEventListener("input", renderGlossary);

    // 5. Wishlist View
    function renderWishlist() {
      const navEl = document.getElementById("wishlist-nav");
      const detailEl = document.getElementById("wishlist-detail");
      const items = [{ key: "main", label: "누적 수집 요청 목록 (to_acquire)" }].concat(
        DATA.wishlist.daily.map(d => ({ key: d.date, label: d.title }))
      );
      navEl.innerHTML = items.map(it => `
        <button class="side-item ${state.selectedWishlistKey === it.key ? "active" : ""}" data-wkey="${escapeHtml(it.key)}">${escapeHtml(it.label)}</button>
      `).join("");
      navEl.querySelectorAll("[data-wkey]").forEach(btn => {
        btn.addEventListener("click", () => {
          state.selectedWishlistKey = btn.dataset.wkey;
          renderWishlist();
        });
      });
      if (state.selectedWishlistKey === "main") {
        detailEl.innerHTML = DATA.wishlist.main_html || `<div class="empty-state">아직 수집 요청 목록이 비어 있습니다.</div>`;
      } else {
        const rep = DATA.wishlist.daily.find(d => d.date === state.selectedWishlistKey);
        detailEl.innerHTML = rep ? rep.html : "";
      }
      renderMath(detailEl);
    }

    // Floating Glossary Tooltip & Click Popover
    const pop = document.getElementById("glossary-popover");
    let hideTimer = null;

    function showPopover(targetEl, pin) {
      const term = targetEl.dataset.term;
      const info = DATA.glossary[term];
      if (!info) return;
      clearTimeout(hideTimer);
      document.getElementById("gp-abbr").textContent = term;
      document.getElementById("gp-ko").textContent = info.ko || "";
      document.getElementById("gp-full").textContent = info.full || "";
      document.getElementById("gp-desc").textContent = info.desc || "";
      document.getElementById("gp-hint").textContent = pin ? "고정됨 (바깥 클릭 시 닫힘)" : "클릭하면 고정됩니다";
      document.getElementById("gp-filter-btn").onclick = () => {
        state.pinnedTerm = null;
        pop.style.display = "none";
        state.search = term;
        document.getElementById("search-input").value = term;
        state.selectedNoteId = null;
        switchView("library");
      };

      pop.style.display = "block";
      const rect = targetEl.getBoundingClientRect();
      const popRect = pop.getBoundingClientRect();
      let left = rect.left;
      if (left + popRect.width > window.innerWidth - 16) left = window.innerWidth - popRect.width - 16;
      if (left < 16) left = 16;
      let top = rect.bottom + 8;
      if (top + popRect.height > window.innerHeight - 16) top = rect.top - popRect.height - 8;
      if (top < 16) top = 16;
      pop.style.left = left + "px";
      pop.style.top = top + "px";
    }

    document.addEventListener("mouseover", (e) => {
      const el = e.target.closest(".glossary-term");
      if (el && !state.pinnedTerm) showPopover(el, false);
    });
    document.addEventListener("mouseout", (e) => {
      const el = e.target.closest(".glossary-term");
      if (el && !state.pinnedTerm) {
        hideTimer = setTimeout(() => { if (!state.pinnedTerm) pop.style.display = "none"; }, 180);
      }
    });
    pop.addEventListener("mouseenter", () => clearTimeout(hideTimer));
    pop.addEventListener("mouseleave", () => {
      if (!state.pinnedTerm) hideTimer = setTimeout(() => { pop.style.display = "none"; }, 180);
    });
    document.addEventListener("click", (e) => {
      const el = e.target.closest(".glossary-term");
      if (el) {
        e.stopPropagation();
        state.pinnedTerm = el.dataset.term;
        showPopover(el, true);
        return;
      }
      if (!e.target.closest("#glossary-popover")) {
        state.pinnedTerm = null;
        pop.style.display = "none";
      }
    });

    // Mobile filter collapse toggle
    const filterPanel = document.getElementById("filter-panel");
    const toggleFilterBtn = document.getElementById("toggle-mobile-filters");
    if (filterPanel && toggleFilterBtn) {
      toggleFilterBtn.addEventListener("click", () => {
        const collapsed = filterPanel.classList.toggle("mobile-collapsed");
        toggleFilterBtn.textContent = collapsed ? "필터 펼치기 ▾" : "필터 접기 ▴";
      });
    }

    // Boot
    renderStats();
    renderFacets();
    initMapSelectors();
    renderHome();
    renderLibraryMain();
  })();
  </script>
</body>
</html>
"""


if __name__ == "__main__":
    build()
