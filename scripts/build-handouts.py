#!/usr/bin/env python3
"""Validate repository integrity and build the 2-page printable PDF handout.

Single source of truth:
  - skills/*/SKILL.md (YAML frontmatter: live catalog and auto-trigger flags)
  - skills/develop/SKILL.md and skills/context/SKILL.md (registered playbooks, principles, and guides)
  - docs/quick-reference.md (command descriptions and groupings)
  - docs/assets/architecture-overview.svg (overview diagram)
  - scripts/handout-template.html (print layout)
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
QUICK_REF_MD = REPO_ROOT / "docs" / "quick-reference.md"
OVERVIEW_SVG = REPO_ROOT / "docs" / "assets" / "architecture-overview.svg"
TEMPLATE_HTML = REPO_ROOT / "scripts" / "handout-template.html"
PDF_OUT = REPO_ROOT / "docs" / "handouts" / "agent-skills-handout.pdf"
DEVELOP_SKILL_MD = SKILLS_DIR / "develop" / "SKILL.md"
CONTEXT_SKILL_MD = SKILLS_DIR / "context" / "SKILL.md"
PLAYBOOKS_DIR = SKILLS_DIR / "develop" / "playbooks"
PRINCIPLES_DIR = SKILLS_DIR / "develop" / "references" / "principles"
CONTEXT_REFS_DIR = SKILLS_DIR / "context" / "references"

REQUIRED_SUPPORT_FILES = [
    "AGENTS.md",
    "CLAUDE.md",
    "README.md",
    ".github/workflows/ci.yml",
    "docs/installing.md",
    "docs/editing-skills.md",
    "docs/maintaining-handout.md",
    "docs/harness.md",
    "docs/overview.md",
    "docs/quick-reference.md",
    "docs/assets/architecture-overview.svg",
    "docs/validation.md",
    "scripts/build-handouts.py",
    "scripts/handout-template.html",
    "skills/develop/worker.md",
    "skills/develop/references/config-and-subagents.md",
    "skills/audit-comments/references/comment-auditor.md",
    "skills/create-verification-skill/references/feature-map-example/README.md",
    "skills/create-verification-skill/references/feature-map-example/create-note.md",
    "skills/create-verification-skill/references/feature-map-example/search.md",
]

LINK_CHECK_DOCS = [
    REPO_ROOT / "README.md",
    REPO_ROOT / "AGENTS.md",
    REPO_ROOT / "CLAUDE.md",
    REPO_ROOT / "docs" / "installing.md",
    REPO_ROOT / "docs" / "editing-skills.md",
    REPO_ROOT / "docs" / "maintaining-handout.md",
    REPO_ROOT / "docs" / "overview.md",
    REPO_ROOT / "docs" / "quick-reference.md",
    REPO_ROOT / "docs" / "harness.md",
    REPO_ROOT / "docs" / "validation.md",
]
EXPECTED_PDF_PAGES = 2
STALE_PATTERN = re.compile(
    r"poteto-mode|poteto-agent|comment-sicko|pstack-models|cursor-team-kit|"
    r"/deslop|no-comments|control-ui|control-cli|principle-|\.cursor/plugins|"
    r"claude-opus-5-5|claude-fable-5-2"
)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_skill_catalog() -> list[dict]:
    """Read skill name, description presence, and invocation mode from skills/*/SKILL.md."""
    skills: list[dict] = []
    for skill_dir in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file() or skill_md.stat().st_size == 0:
            raise ValueError(f"Missing or empty {skill_md}")
        lines = read_text(skill_md).splitlines()
        if len(lines) < 3 or lines[0].strip() != "---":
            raise ValueError(f"Missing YAML frontmatter in {skill_md}")
        close_idx = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), -1)
        if close_idx < 2:
            raise ValueError(f"Unclosed YAML frontmatter in {skill_md}")
        fm = "\n".join(lines[1:close_idx])
        name_m = re.search(r"(?m)^name:[ \t]*(\S+)[ \t]*$", fm)
        if not name_m or name_m.group(1) != skill_dir.name:
            raise ValueError(f"Frontmatter name mismatch in {skill_md}")
        if not re.search(r"(?m)^description:[ \t]*\S", fm):
            raise ValueError(f"Missing or blank description in {skill_md}")
        manual_only = bool(re.search(r"(?m)^disable-model-invocation:[ \t]*true[ \t]*$", fm))
        skills.append({"name": skill_dir.name, "manual_only": manual_only})
    return skills


def find_stale_references() -> list[str]:
    targets = list(SKILLS_DIR.rglob("*.md")) + [
        REPO_ROOT / "AGENTS.md",
        REPO_ROOT / "CLAUDE.md",
        REPO_ROOT / "README.md",
        REPO_ROOT / "docs" / "installing.md",
        REPO_ROOT / "docs" / "editing-skills.md",
        REPO_ROOT / "docs" / "maintaining-handout.md",
        REPO_ROOT / "docs" / "harness.md",
        REPO_ROOT / "docs" / "overview.md",
        REPO_ROOT / "docs" / "quick-reference.md",
    ]
    hits: list[str] = []
    for path in targets:
        if not path.is_file():
            continue
        for lineno, line in enumerate(read_text(path).splitlines(), start=1):
            if STALE_PATTERN.search(line):
                hits.append(f"{path.relative_to(REPO_ROOT)}:{lineno}: {line.strip()}")
    return hits


def parse_quick_reference(md_text: str) -> tuple[list[list[str]], dict[str, list[list[str]]]]:
    """Split command tables into Page 1 rows (before ``## Other commands``) and Page 2 groups."""
    page1_rows: list[list[str]] = []
    page2_groups: dict[str, list[list[str]]] = {}
    section = "page1"
    heading = ""
    raw_lines: list[str] = []

    def flush() -> None:
        if not heading or len(raw_lines) < 3:
            return
        rows = [[c.strip() for c in ln.strip("|").split("|")] for ln in raw_lines[2:]]
        if section == "page1":
            page1_rows.extend(rows)
        elif section == "page2":
            page2_groups[heading] = rows

    for line in md_text.splitlines():
        h2 = re.match(r"^##\s+(.+?)\s*$", line)
        if h2:
            flush()
            heading = h2.group(1)
            raw_lines = []
            if heading.startswith("Other commands"):
                section = "page2"
            elif heading.startswith("Settings"):
                section = "settings"
            elif section != "page1":
                section = "other"
            continue
        h3 = re.match(r"^###\s+(.+?)\s*$", line)
        if h3:
            flush()
            heading = h3.group(1)
            raw_lines = []
            continue
        if line.strip().startswith("|"):
            raw_lines.append(line.strip())
    flush()
    return page1_rows, page2_groups


def strip_code(text: str) -> str:
    return re.sub(r"`([^`]+)`", r"\1", text).strip()


def format_inline(text: str) -> str:
    escaped = html.escape(text, quote=False)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)


def validate_svg(path: Path) -> tuple[str, str]:
    svg_text = read_text(path)
    root = ET.fromstring(svg_text)
    if root.tag.rsplit("}", 1)[-1] != "svg":
        raise ValueError(f"Expected <svg> root in {path}")
    visible_chunks = [
        "".join(el.itertext())
        for el in root.iter()
        if el.tag.rsplit("}", 1)[-1] == "text"
    ]
    return svg_text, "\n".join(visible_chunks)


def validate_links(ignore: set[Path] | None = None) -> list[str]:
    ignored = {p.resolve() for p in (ignore or set())}
    broken: list[str] = []
    for doc in [*LINK_CHECK_DOCS, *sorted(SKILLS_DIR.rglob("*.md"))]:
        if not doc.is_file():
            continue
        body = re.sub(r"```.*?```", "", read_text(doc), flags=re.DOTALL)
        for m in re.finditer(r"!?\[[^\]]*\]\(([^)]+)\)", body):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel = unquote(target.split("#", 1)[0])
            if not rel:
                continue
            resolved = (doc.parent / rel).resolve()
            if resolved not in ignored and not resolved.exists():
                broken.append(f"{doc.relative_to(REPO_ROOT)} -> {target}")
    return broken


def validate_support_files() -> None:
    missing = [
        rel
        for rel in REQUIRED_SUPPORT_FILES
        if not (REPO_ROOT / rel).is_file() or (REPO_ROOT / rel).stat().st_size == 0
    ]
    if missing:
        raise ValueError("Missing or empty required files:\n  " + "\n  ".join(missing))


def validate_registered_assets() -> dict[str, int]:
    """Verify non-empty playbooks, principles, and context guides match their router indexes."""
    playbook_paths = sorted(PLAYBOOKS_DIR.glob("*.md"))
    principle_paths = sorted(PRINCIPLES_DIR.glob("*.md"))
    context_paths = sorted(CONTEXT_REFS_DIR.rglob("*.md"))

    for label, paths in (
        ("playbooks", playbook_paths),
        ("principles", principle_paths),
        ("context guides", context_paths),
    ):
        if not paths:
            raise ValueError(f"No {label} found")
        empty = [str(p.relative_to(REPO_ROOT)) for p in paths if p.stat().st_size == 0]
        if empty:
            raise ValueError(f"Empty {label}:\n  " + "\n  ".join(empty))

    develop_text = read_text(DEVELOP_SKILL_MD)
    disk_playbooks = {p.name for p in playbook_paths}
    indexed_playbooks = set(re.findall(r"playbooks/([a-z0-9-]+\.md)", develop_text))
    if disk_playbooks != indexed_playbooks:
        raise ValueError(
            "Playbook mismatch vs skills/develop/SKILL.md "
            f"(unregistered={sorted(disk_playbooks - indexed_playbooks)}, "
            f"missing={sorted(indexed_playbooks - disk_playbooks)})"
        )

    principles_sec = re.search(r"(?ms)^## Principles\s*\n(.*?)(?=^## |\Z)", develop_text)
    if not principles_sec:
        raise ValueError("Missing '## Principles' section in skills/develop/SKILL.md")
    disk_principles = {p.name for p in principle_paths}
    indexed_principles = set(re.findall(r"`([a-z0-9-]+\.md)`", principles_sec.group(1)))
    if disk_principles != indexed_principles:
        raise ValueError(
            "Principle mismatch vs skills/develop/SKILL.md "
            f"(unregistered={sorted(disk_principles - indexed_principles)}, "
            f"missing={sorted(indexed_principles - disk_principles)})"
        )

    context_text = read_text(CONTEXT_SKILL_MD)
    disk_contexts = {p.relative_to(CONTEXT_REFS_DIR).as_posix() for p in context_paths}
    indexed_contexts = set(re.findall(r"\(references/([^)\s]+\.md)\)", context_text))
    if disk_contexts != indexed_contexts:
        raise ValueError(
            "Context guide mismatch vs skills/context/SKILL.md "
            f"(unregistered={sorted(disk_contexts - indexed_contexts)}, "
            f"missing={sorted(indexed_contexts - disk_contexts)})"
        )

    return {
        "playbooks": len(playbook_paths),
        "principles": len(principle_paths),
        "contexts": len(context_paths),
    }


def compute_fingerprint(skills: list[dict], quick_ref: str, svg: str, template: str) -> str:
    h = hashlib.sha256()
    h.update(json.dumps({"skills": skills}, sort_keys=True).encode("utf-8"))
    for chunk in (quick_ref, svg, template):
        h.update(chunk.replace("\r\n", "\n").encode("utf-8"))
    return h.hexdigest()[:12]


def inspect_pdf(path: Path) -> tuple[int, str | None]:
    """Return ``(page_count, embedded_rev_fingerprint)`` from a PDF file."""
    data = path.read_bytes()
    if not data.startswith(b"%PDF-"):
        raise ValueError(f"Invalid PDF header: {path}")
    counts = [
        int(m.group(1))
        for m in re.finditer(rb"/Type\s*/Pages\b[^<>]*?/Count\s+(\d+)", data, re.DOTALL)
    ]
    leaf = len(re.findall(rb"/Type\s*/Page(?![a-zA-Z])", data))
    pages = max(counts) if counts else leaf
    if counts and leaf and pages != leaf:
        raise ValueError(f"PDF page count mismatch: /Count={pages}, /Page={leaf}")
    rev_m = re.search(rb"/Title\s*\([^)]*\[rev ([0-9a-f]{12})\][^)]*\)", data)
    return pages, rev_m.group(1).decode("ascii") if rev_m else None


def load_and_validate(check_pdf: bool) -> dict:
    validate_support_files()
    skills = load_skill_catalog()
    counts = validate_registered_assets()
    quick_ref_text = read_text(QUICK_REF_MD)
    svg_text, svg_visible_text = validate_svg(OVERVIEW_SVG)
    template_text = read_text(TEMPLATE_HTML)

    page1_rows, group_tables = parse_quick_reference(quick_ref_text)
    if not page1_rows:
        raise ValueError("Missing Page 1 command tables before '## Other commands' in docs/quick-reference.md")
    if not group_tables:
        raise ValueError("Missing '## Other commands' tables in docs/quick-reference.md")

    page1_cmds = [strip_code(row[0]).lstrip("/") for row in page1_rows]
    page2_cmds = [
        strip_code(row[0]).lstrip("/")
        for rows in group_tables.values()
        for row in rows
    ]
    doc_cmds = page1_cmds + page2_cmds

    live_names = [s["name"] for s in skills]
    if len(doc_cmds) != len(set(doc_cmds)):
        raise ValueError("Duplicate commands in docs/quick-reference.md")
    missing = sorted(set(live_names) - set(doc_cmds))
    extra = sorted(set(doc_cmds) - set(live_names))
    if missing or extra:
        raise ValueError(f"Skill mismatch vs docs/quick-reference.md (missing={missing}, extra={extra})")

    svg_cmds = sorted(
        name
        for name in live_names
        if re.search(rf"(?<![\w-])/{re.escape(name)}(?![\w-])", svg_visible_text)
    )
    if svg_cmds != sorted(page1_cmds):
        raise ValueError(
            "Page 1 SVG commands must match docs/quick-reference.md sections before "
            f"'## Other commands' (svg={svg_cmds}, quick_ref={sorted(page1_cmds)})"
        )

    broken = validate_links(ignore=set() if check_pdf else {PDF_OUT})
    if broken:
        raise ValueError("Broken Markdown links:\n  " + "\n  ".join(broken))
    stale = find_stale_references()
    if stale:
        raise ValueError("Stale upstream or retired references:\n  " + "\n  ".join(stale))

    fingerprint = compute_fingerprint(skills, quick_ref_text, svg_text, template_text)
    if check_pdf:
        if not PDF_OUT.is_file():
            raise ValueError(f"Missing PDF: {PDF_OUT.relative_to(REPO_ROOT)}")
        pages, pdf_rev = inspect_pdf(PDF_OUT)
        if pages != EXPECTED_PDF_PAGES:
            raise ValueError(f"Expected {EXPECTED_PDF_PAGES} PDF pages, found {pages}")
        if pdf_rev != fingerprint:
            raise ValueError(
                f"PDF handout is stale (expected rev {fingerprint}, found {pdf_rev}). "
                "Run: uv run --no-project python scripts/build-handouts.py"
            )

    return {
        "skills": skills,
        "counts": counts,
        "group_tables": group_tables,
        "svg": svg_text,
        "template": template_text,
        "fingerprint": fingerprint,
    }


def render_html(data: dict) -> str:
    other_command_count = sum(len(rows) for rows in data["group_tables"].values())
    groups_html: list[str] = []
    for group_name, rows in data["group_tables"].items():
        items = []
        for cmd_raw, use_raw in rows:
            cmd = html.escape(strip_code(cmd_raw))
            items.append(
                f'<div class="cmd-item"><span class="cmd-name">{cmd}</span> '
                f"{format_inline(use_raw)}</div>"
            )
        block = (
            f'<div class="group-box">'
            f'<div class="group-head">{html.escape(group_name)}</div>'
            f'{"".join(items)}</div>'
        )
        groups_html.append(block)

    replacements = {
        "{{FINGERPRINT}}": data["fingerprint"],
        "{{SVG}}": data["svg"],
        "{{OTHER_COMMAND_COUNT}}": str(other_command_count),
        "{{COMMAND_GROUPS}}": "".join(groups_html),
    }
    out = data["template"]
    for token, value in replacements.items():
        out = out.replace(token, value)
    return out


def find_browser(explicit: str | None) -> Path | None:
    candidates = [c for c in (explicit, os.environ.get("HANDOUT_BROWSER")) if c]
    for name in ("chrome", "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "msedge"):
        found = shutil.which(name)
        if found:
            candidates.append(found)
    candidates.extend([
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        "/usr/bin/google-chrome",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
    ])
    return next((Path(p) for p in candidates if Path(p).is_file()), None)


def render_pdf(browser: Path, html_path: Path, pdf_out: Path) -> None:
    pdf_out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="handout-chrome-") as profile_dir:
        cmd = [
            str(browser),
            "--headless=new",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            "--allow-file-access-from-files",
            f"--user-data-dir={profile_dir}",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_out.resolve()}",
            html_path.resolve().as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if res.returncode != 0 or not pdf_out.is_file():
            raise RuntimeError(f"Browser PDF render failed (rc={res.returncode}): {res.stderr.strip()}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate aides and build the 2-page PDF handout.")
    parser.add_argument("--check", action="store_true", help="Verify parity, links, SVG, and fresh 2-page PDF.")
    parser.add_argument("--browser", help="Path to Chrome, Edge, or Chromium binary.")
    parser.add_argument("--html-out", type=Path, help="Optional path to save rendered HTML for manual print.")
    args = parser.parse_args()

    try:
        data = load_and_validate(check_pdf=args.check)
        if args.check:
            n = len(data["skills"])
            c = data["counts"]
            print(
                f"OK: skills={n}/{n} | playbooks={c['playbooks']} | principles={c['principles']} | "
                f"contexts={c['contexts']} | support=ok | svg=valid | links=ok | stale=0 | "
                f"pdf=2 pages (rev {data['fingerprint']})"
            )
            return 0

        rendered = render_html(data)
        if args.html_out:
            args.html_out.parent.mkdir(parents=True, exist_ok=True)
            args.html_out.write_text(rendered, encoding="utf-8")

        browser = find_browser(args.browser)
        if not browser:
            print(
                "ERROR: Chrome, Edge, or Chromium not found. Pass --browser <path> or --html-out <file>.",
                file=sys.stderr,
            )
            return 1

        with tempfile.TemporaryDirectory(prefix="handout-html-") as tmpdir:
            html_path = args.html_out if args.html_out else Path(tmpdir) / "handout.html"
            if not args.html_out:
                html_path.write_text(rendered, encoding="utf-8")
            render_pdf(browser, html_path, PDF_OUT)

        pages, rev = inspect_pdf(PDF_OUT)
        if pages != EXPECTED_PDF_PAGES or rev != data["fingerprint"]:
            raise RuntimeError(f"Unexpected PDF output: pages={pages}, rev={rev}")

        n = len(data["skills"])
        print(
            f"Built {PDF_OUT.relative_to(REPO_ROOT)} ({pages} pages, {PDF_OUT.stat().st_size:,} bytes, "
            f"rev {rev}) via {browser.name} | skills={n}/{n}"
        )
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
