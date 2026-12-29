#!/usr/bin/env python3
"""동화Lab 업로드 묶음 만들기.

    python3 scripts/build_lab_package.py

결과: dongwhalab/ 폴더 (매번 지우고 새로 만든다). 안의 것을 통째로 올린다. 구성은 START.md 참조.

  - dds-guide.html     적용 가이드 (guides/index.html)
  - dds-for-claude.md  AI에 넣는 파일 1개 — 문서 9개를 합침
  - docs/              전체 문서 · 토큰 · 예시

동화Lab 업로드 규칙에 맞춘다 (2026-12-29 업로드 창에서 확인):
  - 경로는 영문 소문자 · 숫자 · - . _ 만. 그래서 이름을 소문자로 바꾸고 문서 안의 링크도 같이 바꾼다
  - 허용 확장자만. zip · py · 확장자 없는 파일은 올릴 수 없어 뺀다
  - 올리지 않는 파일로 가는 링크는 글자로 바꾼다
  - 다운로드는 맨 바깥 파일만 허용할 수 있다. 개발자용 토큰 파일은 가이드 안에 넣어 거기서 받게 한다
HTML은 토큰 CSS를 파일 안에 넣는다 — 하나만 내려받아 열어도 보이게.
"""
from __future__ import annotations

import posixpath
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "dongwhalab"
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()

GUIDE_SRC, GUIDE = "guides/index.html", "dds-guide.html"
CLAUDE = "dds-for-claude.md"
FOR_CLAUDE = [
    "AGENTS.md", "design.md", "dist/tokens.css",
    "components/button.md", "components/input.md", "components/table.md", "components/overlay.md",
    "components/feedback.md",
    "foundations/writing.md",
]
DOCS = ["START.md", "README.md", "HANDOVER.md", "design.md", "AGENTS.md", "CHANGELOG.md", "MIGRATION.md"]
GLOBS = ["foundations/*.md", "foundations/*.json", "components/*.md", "guides/*.md", "dist/*"]

ALLOWED_NAME = re.compile(r"[a-z0-9._/-]+")
ALLOWED_EXT = {".html", ".md", ".css", ".js", ".json", ".png", ".jpg", ".jpeg", ".gif", ".webp",
               ".svg", ".pdf", ".woff", ".woff2", ".ttf"}
TOKENS_LINK = re.compile(r'<link rel="stylesheet" href="(?:\./|\.\./)dist/tokens\.css"\s*/>')
EXTERNAL = re.compile(r"(?:[a-z]+:|#|//)", re.I)


def tracked(path: str) -> bool:
    """git이 추적하는 파일만 올린다 — 작업 중인 예시가 섞이지 않게."""
    r = subprocess.run(["git", "ls-files", "--error-unmatch", path], cwd=ROOT, capture_output=True)
    return r.returncode == 0


def relink(text: str, src: str, dest: dict[str, str]) -> str:
    """src 문서의 상대 링크를 묶음 안의 새 경로로 바꾼다."""
    def target(url: str) -> str | None:
        """새 주소. 묶음에 없는 파일이면 None, 손댈 것이 없으면 그대로."""
        if EXTERNAL.match(url):
            return url
        path, mark, frag = url.partition("#")
        full = posixpath.normpath(posixpath.join(posixpath.dirname(src), path))
        if full in dest:
            return posixpath.relpath(dest[full], posixpath.dirname(dest[src]) or ".") + mark + frag
        if any(d.startswith(full + "/") for d in dest):
            return posixpath.relpath("docs/" + full.lower(), posixpath.dirname(dest[src]) or ".") + mark + frag
        return None if (ROOT / full).exists() else url

    def md(m: re.Match) -> str:
        new = target(m.group(2))
        return m.group(1) if new is None else f"[{m.group(1)}]({new})"

    def a(m: re.Match) -> str:
        new = target(m.group(2))
        return m.group(4) if new is None else f'<a{m.group(1)}href="{new}"{m.group(3)}>{m.group(4)}</a>'

    if src.endswith(".md"):
        return re.sub(r"\[([^\]\n]*)\]\(([^)\s]+)\)", md, text)
    return re.sub(r'<a(\s[^>]*?)href="([^"]+)"([^>]*)>(.*?)</a>', a, text, flags=re.S)


def embed_files(html: str) -> str:
    """가이드의 data-embed 링크가 저장할 파일 내용을 페이지에 넣는다 (dist/ 파일)."""
    blocks = ""
    for name in re.findall(r'data-embed="([^"]+)"', html):
        body = (ROOT / "dist" / name).read_text(encoding="utf-8")
        assert "</script" not in body.lower(), name
        blocks += f'<script type="text/plain" id="embed-{name}">{body}</script>\n'
    return html.replace("</body>", blocks + "</body>", 1)


def for_claude() -> str:
    parts = [
        f"# DDS v{VERSION} — AI용 문서 묶음\n\n"
        "> 동화 사내 시스템 화면 규칙(Dongwha Design System). 아래 문서 9개를 하나로 합친 파일이다.\n"
        "> 화면을 만들기 전에 AGENTS.md 부분부터 읽는다. 문서 안에서 다른 문서를 링크하면 이 파일의 해당 부분을 본다.\n"
        "> 여기에 없는 문서를 가리키면 내용을 추측하지 말고 `[미확인: 무엇]`으로 표시한다.\n"
        "> HTML 한 파일로 만들 때는 tokens.css 부분을 `<style>` 안에 넣고 `var(--…)` 이름으로 쓴다.\n\n"
        + "\n".join(f"{i}. {p}" for i, p in enumerate(FOR_CLAUDE, 1))
    ]
    for p in FOR_CLAUDE:
        body = (ROOT / p).read_text(encoding="utf-8").strip()
        if p.endswith(".css"):
            body = f"```css\n{body}\n```"
        parts.append(f"<document path=\"{p}\">\n\n{body}\n\n</document>")
    return "\n\n".join(parts) + "\n"


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)

    pages = ["index.html"] + [p for p in (str(x.relative_to(ROOT)) for x in sorted((ROOT / "examples").glob("*.html")))
                              if tracked(p)]
    sources = DOCS + [str(p.relative_to(ROOT)) for g in GLOBS for p in sorted(ROOT.glob(g))] + pages
    dest = {s: "docs/" + s.lower() for s in sources}
    dest[GUIDE_SRC] = GUIDE
    dest[f"dongwhalab/{CLAUDE}"] = CLAUDE

    bad = [d for d in dest.values() if not ALLOWED_NAME.fullmatch(d) or Path(d).suffix not in ALLOWED_EXT]
    if bad or len(set(dest.values())) != len(dest):
        print(f"✗ 동화Lab에 올릴 수 없는 이름: {bad or '소문자로 바꾸면 겹침'}")
        return 1

    tokens = (ROOT / "dist" / "tokens.css").read_text(encoding="utf-8")
    inline = "<style>/* DDS 토큰 — dist/tokens.css 를 그대로 넣음 (단독 열기용) */\n" + tokens + "\n</style>"
    for src in sources + [GUIDE_SRC]:
        out = OUT / dest[src]
        out.parent.mkdir(parents=True, exist_ok=True)
        if not src.endswith((".md", ".html")):
            shutil.copy2(ROOT / src, out)
            continue
        text = relink((ROOT / src).read_text(encoding="utf-8"), src, dest)
        if src.endswith(".html"):
            text, n = TOKENS_LINK.subn(lambda _: inline, text, count=1)
            if n != 1:
                print(f"✗ {src}: tokens.css 링크를 찾지 못함")
                return 1
        if src == GUIDE_SRC:
            text = embed_files(text)
        out.write_text(text, encoding="utf-8")
    (OUT / CLAUDE).write_text(for_claude(), encoding="utf-8")

    print(f"✓ dongwhalab/ — {GUIDE} · {CLAUDE} · docs/ (파일 {len(dest)}개)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
