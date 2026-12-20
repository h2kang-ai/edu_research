#!/usr/bin/env python3
"""inbox/ 폴더의 신규 PDF를 스캔하고 정리 상태 및 노트 초안 생성을 돕는 스크립트."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INBOX_DIR = ROOT / "inbox"
NOTES_PAPERS = ROOT / "notes" / "papers"
NOTES_BOOKS = ROOT / "notes" / "books"
TEMPLATES_DIR = ROOT / "templates"


def slugify(name: str) -> str:
    stem = Path(name).stem.lower()
    stem = re.sub(r"[^a-z0-9가-힣]+", "-", stem).strip("-")
    return stem or "untitled"


def scan_inbox() -> list[Path]:
    if not INBOX_DIR.exists():
        return []
    return sorted(p for p in INBOX_DIR.iterdir() if p.is_file() and p.suffix.lower() == ".pdf")


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan inbox/ for new PDFs and optionally scaffold a note template.")
    parser.add_argument("--scaffold", help="PDF filename in inbox/ to scaffold a note for")
    parser.add_argument("--type", choices=["paper", "book"], default="paper", help="Type of note to scaffold")
    args = parser.parse_args()

    pdfs = scan_inbox()
    if not args.scaffold:
        if not pdfs:
            print("inbox/에 대기 중인 PDF 파일이 없습니다.")
            return 0
        print(f"inbox/ 대기 중인 PDF ({len(pdfs)}건):")
        for idx, p in enumerate(pdfs, 1):
            size_mb = p.stat().st_size / (1024 * 1024)
            print(f"  {idx}. {p.name} ({size_mb:.2f} MB)")
        return 0

    pdf_path = INBOX_DIR / args.scaffold
    if not pdf_path.exists():
        print(f"파일을 찾을 수 없습니다: {pdf_path}")
        return 1

    slug = slugify(pdf_path.name)
    if args.type == "paper":
        dst = NOTES_PAPERS / f"{slug}.md"
        template = (TEMPLATES_DIR / "paper_note.md").read_text(encoding="utf-8")
        content = template.replace("paper-YYYY-firstauthor-shortkey", f"paper-{slug}")
        content = content.replace("library/papers/YYYY_firstauthor_shortkey.pdf", f"library/papers/{pdf_path.name}")
    else:
        book_dir = NOTES_BOOKS / slug
        book_dir.mkdir(parents=True, exist_ok=True)
        dst = book_dir / "ch01_overview.md"
        template = (TEMPLATES_DIR / "book_chapter_note.md").read_text(encoding="utf-8")
        content = template.replace("book-slug-ch01", f"book-{slug}-ch01")
        content = content.replace("library/books/book_slug.pdf", f"library/books/{pdf_path.name}")

    if dst.exists():
        print(f"이미 노트가 존재합니다: {dst}")
        return 1

    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(content, encoding="utf-8")
    print(f"초안 생성 완료: {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
