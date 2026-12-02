#!/usr/bin/env python3
"""DDS MCP 서버 — 로컬 시제품 (1단계)

AI가 Dongwha Design System(DDS)의 규칙·문서·토큰을 **버전별로 조회**하게 해 주는 MCP 서버.
읽기 전용이고, 개인정보가 없고, 추가 설치가 필요 없다 (Python 기본 기능만 사용).

동작
  - 표준 입력/출력으로 MCP(JSON-RPC) 메시지를 주고받는다 (stdio 방식 — 각자 컴퓨터에서 실행)
  - DDS 저장소의 버전 태그(v2.5.0 등)를 처음 쓸 때 한 번 내려받아 캐시에 둔다
  - 버전을 지정하지 않으면 지금 프로젝트에 고정된 버전(DDS_VERSION)을 기준으로 한다

환경 변수 (선택)
  DDS_REPO       DDS 저장소 주소 (기본: GitHub)
  DDS_MCP_CACHE  버전별 캐시 폴더 (기본: ~/.cache/dds-mcp)

2단계(전사 등록부)에서는 공식 SDK + Streamable HTTP 방식으로 옮긴다. 툴 이름·설명·응답은 그대로 쓴다.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

SERVER_NAME = "dds"
SERVER_VERSION = "0.1.0"
REPO = os.environ.get("DDS_REPO", "https://github.com/bykim820-max/Dongwha_DDS.git")
CACHE = Path(os.environ.get("DDS_MCP_CACHE") or Path.home() / ".cache" / "dds-mcp")
PROJECT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())

SUPPORTED_PROTOCOLS = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"]
FALLBACK_PROTOCOL = "2025-06-18"

GIT_ENV = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
VER_RE = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")


def log(*args):
    print("[dds-mcp]", *args, file=sys.stderr, flush=True)


class ToolError(Exception):
    """AI에게 그대로 보여 줄 오류. 다음에 무엇을 하면 되는지까지 적는다."""


# ── 버전 ────────────────────────────────────────────────────────────────

def vkey(v):
    return tuple(int(x) for x in v.split("."))


def norm(v):
    m = VER_RE.match(str(v).strip())
    if not m:
        raise ToolError(f"버전 형식이 아닙니다: {v!r} — 예: 2.5.0")
    return ".".join(m.groups())


_versions = {"at": 0.0, "list": []}


def all_versions():
    """공개된 DDS 버전 목록 (태그 기준, 오래된 순). 10분 동안 기억한다."""
    if _versions["list"] and time.time() - _versions["at"] < 600:
        return _versions["list"]
    found = []
    try:
        r = subprocess.run(["git", "ls-remote", "--tags", "--refs", REPO, "v*"],
                           capture_output=True, text=True, timeout=20, env=GIT_ENV)
        if r.returncode == 0:
            for line in r.stdout.splitlines():
                m = re.search(r"refs/tags/v(\d+\.\d+\.\d+)$", line)
                if m:
                    found.append(m.group(1))
    except (OSError, subprocess.TimeoutExpired):
        pass
    if not found:  # 오프라인 — 이미 받아 둔 버전으로
        found = [p.name[1:] for p in CACHE.glob("v*") if (p / ".complete").exists()]
        if not found:
            raise ToolError("DDS 버전 목록을 가져오지 못했습니다. 네트워크(github.com) 접속을 확인하세요.")
    found = sorted(set(found), key=vkey)
    _versions.update(at=time.time(), list=found)
    return found


def latest():
    return all_versions()[-1]


# ── 프로젝트에 고정된 버전 ───────────────────────────────────────────────

def project_files(name, limit=5):
    """프로젝트 안에서 이름이 name인 파일. git 저장소면 git이 아는 파일만 본다."""
    try:
        r = subprocess.run(["git", "-C", str(PROJECT), "ls-files", "--cached", "--others",
                            "--exclude-standard", "--", f"*{name}"],
                           capture_output=True, text=True, timeout=10)
        if r.returncode == 0:
            return [PROJECT / p for p in r.stdout.splitlines() if Path(p).name == name][:limit]
    except (OSError, subprocess.TimeoutExpired):
        pass
    found, skip = [], {"node_modules", ".git", "dist", "build"}
    for root, dirs, files in os.walk(PROJECT):
        if len(Path(root).relative_to(PROJECT).parts) >= 5:
            dirs[:] = []
        else:
            dirs[:] = [d for d in dirs if d not in skip]
        if name in files:
            found.append(Path(root) / name)
            if len(found) >= limit:
                break
    return found


def rel(p):
    try:
        return str(p.relative_to(PROJECT))
    except ValueError:
        return str(p)


def pinned():
    """(고정 버전 또는 None, 근거 설명)"""
    if (PROJECT / "VERSION").is_file() and (PROJECT / "plugins" / "dds").is_dir():
        try:
            return norm((PROJECT / "VERSION").read_text(encoding="utf-8")), "DDS 저장소 자체 — VERSION 파일 (작업 중인 버전)"
        except (ToolError, OSError):
            pass
    for f in project_files("DDS_VERSION"):
        try:
            return norm(f.read_text(encoding="utf-8")), f"{rel(f)}"
        except (ToolError, OSError):
            continue
    for f in project_files("tokens.css"):
        try:
            head = "\n".join(f.read_text(encoding="utf-8").splitlines()[:5])
        except OSError:
            continue
        m = re.search(r"DDS v(\d+\.\d+\.\d+)", head)
        if m:
            return m.group(1), f"{rel(f)} 헤더 (DDS_VERSION 파일 없음)"
        if re.search(r"DDS v2\.0 ", head):
            return None, (f"{rel(f)} — 헤더가 'v2.0'인 구버전 파일. v2.4.0 이전 파일은 내용과 무관하게 "
                          "헤더가 전부 v2.0이라 실제 버전을 알 수 없다 (/dds:check로 판별)")
    return None, "이 프로젝트에서 DDS를 찾지 못함 (DDS_VERSION · tokens.css 없음)"


def resolve(version):
    """요청 버전 → (버전, 왜 이 버전인지)"""
    if version:
        v = norm(version)
        if v not in all_versions():
            raise ToolError(f"v{v}는 없는 버전입니다. 있는 버전: " + ", ".join("v" + x for x in all_versions()))
        return v, "요청한 버전"
    p, why = pinned()
    if p and p in all_versions():
        return p, f"이 프로젝트에 고정된 버전 — {why}"
    return latest(), f"최신 버전 (프로젝트 고정 버전을 쓰지 못함: {why})"


# ── 버전별 스냅샷 (처음 한 번 내려받고 캐시) ─────────────────────────────

def snapshot(v):
    dest = CACHE / f"v{v}"
    if (dest / ".complete").exists():
        return dest
    CACHE.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix=f".v{v}-", dir=CACHE))
    work = tmp / "repo"
    try:
        r = subprocess.run(["git", "-c", "advice.detachedHead=false", "clone", "--quiet", "--depth", "1",
                            "--branch", f"v{v}", REPO, str(work)],
                           capture_output=True, text=True, timeout=120, env=GIT_ENV)
        if r.returncode != 0:
            raise ToolError(f"DDS v{v}를 내려받지 못했습니다: {r.stderr.strip()[:200]}")
        shutil.rmtree(work / ".git", ignore_errors=True)
        (work / ".complete").write_text(v, encoding="utf-8")
        try:
            work.rename(dest)
        except OSError:
            pass  # 다른 프로세스가 먼저 받아 둠
    except subprocess.TimeoutExpired:
        raise ToolError(f"DDS v{v}를 내려받는 데 시간이 너무 오래 걸립니다. 네트워크를 확인하세요.")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return dest


# ── 마크다운 ────────────────────────────────────────────────────────────

HEADING = re.compile(r"^(#{1,6})\s+(.*)$")


def headings(text):
    """코드 블록 안의 '#'은 제외한 (줄 번호, 레벨, 제목)"""
    out, fence = [], False
    for i, line in enumerate(text.splitlines()):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        m = None if fence else HEADING.match(line)
        if m:
            out.append((i, len(m.group(1)), m.group(2).strip()))
    return out


def section(text, query):
    """'0' · '3.2' · '§3' 같은 번호, 또는 '선택 기준' 같은 제목 일부로 절 하나를 꺼낸다."""
    q = str(query).strip().lstrip("§").strip()
    hs = headings(text)
    numeric = re.fullmatch(r"\d+(\.\d+)*", q)
    hit = None
    for idx, (ln, lvl, title) in enumerate(hs):
        if numeric:
            if re.match(rf"^{re.escape(q)}\.?\s", title):
                hit = idx
                break
        elif q and q in title:
            hit = idx
            break
    if hit is None:
        return None
    start, lvl = hs[hit][0], hs[hit][1]
    end = next((ln for ln, l, _ in hs[hit + 1:] if l <= lvl), None)
    lines = text.splitlines()
    return "\n".join(lines[start:end]).strip()


def outline(text):
    return "\n".join(f"{'  ' * (l - 2)}- {t}" for _, l, t in headings(text) if 2 <= l <= 3)


def blurb(text):
    """문서 첫 인용문(>) 한 줄 — 목록용 설명"""
    for line in text.splitlines()[:15]:
        if line.startswith(">"):
            s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", line.lstrip("> ").strip())
            return re.sub(r"[*`]", "", s)[:90]
    return ""


# ── 문서 찾기 ───────────────────────────────────────────────────────────

DOC_DIRS = ["components", "foundations", "guides"]
TOP_DOCS = {"design": "design.md", "agents": "AGENTS.md", "changelog": "CHANGELOG.md",
            "migration": "MIGRATION.md", "readme": "README.md"}
NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*(/[A-Za-z0-9][A-Za-z0-9_-]*)?$")


def find_doc(root, name):
    n = str(name).strip().removesuffix(".md")
    if not NAME_RE.match(n):
        raise ToolError(f"문서 이름 형식이 아닙니다: {name!r} — 예: button, colors, components/table")
    if n.lower() in TOP_DOCS:
        p = root / TOP_DOCS[n.lower()]
        return p if p.is_file() else None
    cands = [root / f"{n}.md"] if "/" in n else [root / d / f"{n}.md" for d in DOC_DIRS]
    for p in cands:
        if p.is_file() and p.resolve().is_relative_to(root.resolve()):
            return p
    return None


# ── 토큰 ────────────────────────────────────────────────────────────────

TOKEN_LINE = re.compile(r"^\s*(--[a-z0-9-]+)\s*:\s*(.+?);")


def parse_tokens(css):
    """tokens.css → (라이트 값, 다크 값). 모바일 오버라이드·OS 다크 중복 블록은 건너뛴다."""
    light, dark, ctx, depth = {}, {}, None, 0
    for line in css.splitlines():
        s = line.strip()
        if depth == 0:
            ctx = "light" if s.startswith(":root") else "dark" if s.startswith('[data-theme="dark"]') else None
        m = TOKEN_LINE.match(line)
        if m and ctx and depth >= 1:
            (light if ctx == "light" else dark)[m.group(1)] = m.group(2).strip()
        depth += s.count("{") - s.count("}")
        if depth <= 0:
            depth, ctx = 0, None
    return light, dark


def token_group(name):
    parts = name[2:].split("-")
    return "--" + "-".join(parts[:2] if parts[0] in ("color", "font", "motion") and len(parts) > 2 else parts[:1])


# ── 툴 ──────────────────────────────────────────────────────────────────

def changelog_sections(text):
    """CHANGELOG.md → {버전: 절 본문}"""
    out, cur, buf = {}, None, []
    for line in text.splitlines():
        m = re.match(r"^## \[(\d+\.\d+\.\d+)\]", line)
        if m or (line.startswith("## ") and cur):
            if cur:
                out[cur] = "\n".join(buf).strip().rstrip("-").strip()
            cur, buf = (m.group(1), [line]) if m else (None, [])
            continue
        if cur:
            buf.append(line)
    if cur:
        out[cur] = "\n".join(buf).strip().rstrip("-").strip()
    return out


def tool_version():
    p, why = pinned()
    vs, l = all_versions(), latest()
    rows = [f"| 이 프로젝트 | {'v' + p if p else '알 수 없음'} | {why} |",
            f"| 최신 | v{l} | 공개된 버전: {', '.join('v' + x for x in vs)} |"]
    out = ["# DDS 버전", "", "| | 버전 | 근거 |", "|---|---|---|", *rows, ""]
    if p is None:
        out.append("**상태: 고정 버전 없음.** 프로젝트에 DDS를 처음 넣는 거라면 `/dds:init`, 구버전 파일이 있다면 `/dds:check`를 사용자에게 안내한다.")
    elif p == l:
        out.append("**상태: 최신.**")
    elif vkey(p) > vkey(l):
        out.append("**상태: 공개 전 버전** (태그가 아직 없음). 문서 조회는 최신 공개 버전 기준으로 된다.")
    else:
        newer = [v for v in vs if vkey(p) < vkey(v)]
        warn = []
        try:
            secs = changelog_sections((snapshot(l) / "CHANGELOG.md").read_text(encoding="utf-8"))
            warn = [v for v in newer if "⚠️ **확인 필요**" in secs.get(v, "") and "없음" not in secs.get(v, "").split("⚠️ **확인 필요**")[1][:20]]
        except (ToolError, OSError, IndexError):
            pass
        out.append(f"**상태: 새 버전 있음** — {', '.join('v' + v for v in newer)}")
        if warn:
            out.append(f"- ⚠️ 코드 수정이 필요한 항목이 있는 버전: {', '.join('v' + v for v in warn)}")
        out += ["", "변경 내용은 `dds_changelog`. 버전을 올리는 건 사용자가 요청할 때만 — `/dds:upgrade` 안내.",
                "**UI 작업은 계속 이 프로젝트의 고정 버전 기준으로 한다.** 새 버전에만 있는 토큰을 쓰지 않는다."]
    return "\n".join(out)


def tool_rules(version=None):
    v, why = resolve(version)
    root = snapshot(v)
    agents = root / "AGENTS.md"
    note = ""
    if not agents.is_file():
        l = latest()
        agents = snapshot(l) / "AGENTS.md"
        note = (f"\n> v{v}에는 규칙 문서(AGENTS.md)가 없어 **v{l} 규칙**을 대신 보여 준다. "
                f"토큰 이름은 반드시 `dds_tokens(version='{v}')`에 있는 것만 쓴다.\n")
    a = agents.read_text(encoding="utf-8")
    parts = [section(a, "1"), section(a, "2"), section(a, "3.1")]
    design = root / "design.md"
    if design.is_file():
        d = design.read_text(encoding="utf-8")
        parts += [section(d, "제품 문맥"), section(d, "디자인 금지 규칙")]
    body = "\n\n---\n\n".join(p for p in parts if p)
    return (f"# DDS v{v} 규칙\n\n기준: {why}\n{note}\n"
            "UI 작업에 필요한 부분만 모았다 (읽는 순서 · 절대 규칙 · 코드 생성 절차 · 제품 문맥 · 금지 규칙). "
            "문서 안의 링크는 `dds_get_doc`으로 연다 — 예: `button.md` → `dds_get_doc('button')`.\n\n---\n\n" + body)


def tool_list_docs(version=None):
    v, why = resolve(version)
    root = snapshot(v)
    out = [f"# DDS v{v} 문서 목록", "", f"기준: {why}", "",
           "컴포넌트를 쓰기 전에는 `dds_get_doc(이름, section='0')`으로 **§0 선택 기준**부터 본다 (있는 문서만).", ""]
    labels = {"components": "컴포넌트", "foundations": "기초 (토큰·문구·레이아웃)", "guides": "가이드"}
    for d in DOC_DIRS:
        files = sorted(p for p in (root / d).glob("*.md") if p.name != "README.md") if (root / d).is_dir() else []
        if not files:
            continue
        out += [f"## {labels[d]}", "", "| 이름 | 설명 |", "|---|---|"]
        for p in files:
            out.append(f"| `{p.stem}` | {blurb(p.read_text(encoding='utf-8'))} |")
        out.append("")
    tops = [k for k, f in TOP_DOCS.items() if (root / f).is_file()]
    out.append("기타: " + " · ".join(f"`{k}`" for k in tops))
    return "\n".join(out)


def tool_get_doc(name, section_query=None, version=None):
    v, why = resolve(version)
    root = snapshot(v)
    p = find_doc(root, name)
    if p is None:
        return (f"오류: v{v}에 '{name}' 문서가 없다. `dds_list_docs`로 이름을 확인한다."
                + (" (v2.5.0 이전 버전에는 AGENTS·CHANGELOG·MIGRATION이 없다)" if str(name).lower() in TOP_DOCS else ""))
    text = p.read_text(encoding="utf-8")
    head = f"# DDS v{v} · {p.relative_to(root)}\n\n기준: {why}\n\n---\n\n"
    if section_query is None or str(section_query).strip() == "":
        return head + text
    s = section(text, section_query)
    if s is None:
        return (f"오류: '{p.relative_to(root)}'에서 '{section_query}' 절을 찾지 못했다. 이 문서의 절:\n\n"
                + outline(text) + "\n\n번호(예: '0', '3.2')나 제목 일부로 다시 요청한다.")
    return head + s


def tool_tokens(prefix=None, version=None):
    v, why = resolve(version)
    css_path = snapshot(v) / "dist" / "tokens.css"
    if not css_path.is_file():
        raise ToolError(f"v{v}에는 토큰 파일(dist/tokens.css)이 없다 — 토큰 파일은 v2.1.0부터 있다.")
    light, dark = parse_tokens(css_path.read_text(encoding="utf-8"))
    head = [f"# DDS v{v} 토큰", "", f"기준: {why}",
            "**CSS에서는 `var(이름)`으로만 쓴다.** 아래 값(hex·px)을 직접 쓰지 않는다. 이 목록에 없는 이름은 만들지 않는다.", ""]
    if not prefix:
        groups = {}
        for n in light:
            groups.setdefault(token_group(n), []).append(n)
        rows = [f"| `{g}` | {len(ns)} | `{ns[0]}` |" for g, ns in sorted(groups.items())]
        return "\n".join(head + [f"전체 {len(light)}개. **그룹 이름을 `prefix`로 다시 요청**하면 이름·값을 보여 준다.", "",
                                 "| prefix | 개수 | 예 |", "|---|---|---|", *rows])
    pre = str(prefix).strip()
    if not pre.startswith("--"):
        pre = "--" + pre.lstrip("-")
    names = [n for n in light if n.startswith(pre)] + [n for n in dark if n.startswith(pre) and n not in light]
    if not names:
        near = sorted({token_group(n) for n in light if pre[2:].split("-")[0] in n})
        return "\n".join(head + [f"`{pre}`로 시작하는 토큰이 없다." + (f" 비슷한 그룹: {', '.join(f'`{g}`' for g in near)}" if near else " `prefix` 없이 호출하면 그룹 목록을 보여 준다.")])
    rows = [f"| `{n}` | {light.get(n, '—')} | {dark.get(n, '같음') if n in light else dark.get(n)} |" for n in names]
    return "\n".join(head + [f"`{pre}` — {len(names)}개", "", "| 이름 | 라이트 | 다크 |", "|---|---|---|", *rows])


def tool_changelog(from_version=None, to_version=None):
    l = latest()
    to = norm(to_version) if to_version else l
    if from_version:
        frm = norm(from_version)
    else:
        p, why = pinned()
        if not p:
            raise ToolError(f"기준 버전을 알 수 없다 ({why}). `from_version`을 지정한다.")
        frm = p
    if vkey(frm) >= vkey(to):
        return f"v{frm} → v{to}: 올릴 버전이 없다."
    secs = changelog_sections((snapshot(l) / "CHANGELOG.md").read_text(encoding="utf-8"))
    picked = [v for v in sorted(secs, key=vkey, reverse=True) if vkey(frm) < vkey(v) <= vkey(to)]
    if not picked:
        return f"v{frm} → v{to} 사이에 기록된 변경이 없다."
    warn = [v for v in picked if re.search(r"⚠️ \*\*확인 필요\*\*\s*\n(?!- 없음)", secs[v])]
    head = [f"# DDS 변경 — v{frm} → v{to}", "",
            f"사이 버전: {', '.join('v' + v for v in picked)}",
            f"⚠️ **코드 수정이 필요한 버전: {', '.join('v' + v for v in warn)}** — 파일만 교체해서는 안 고쳐진다. "
            "대응표는 `dds_get_doc('migration', section='4')`." if warn else "코드 수정이 필요한 항목은 없다.",
            "", "---", ""]
    return "\n".join(head) + "\n\n".join(secs[v] for v in picked)


VERSION_PARAM = {"type": "string", "description": "DDS 버전 (예: 2.5.0). 생략하면 이 프로젝트에 고정된 버전, 없으면 최신."}

TOOLS = {
    "dds_version": {
        "fn": tool_version, "params": set(),
        "spec": {
            "name": "dds_version", "title": "DDS 버전 확인",
            "description": ("이 프로젝트에 고정된 DDS 버전과 최신 버전을 비교한다. "
                            "UI 작업을 시작할 때 가장 먼저 한 번 호출해서, 어느 버전 기준으로 작업할지 확인한다."),
            "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
        },
    },
    "dds_rules": {
        "fn": tool_rules, "params": {"version"},
        "spec": {
            "name": "dds_rules", "title": "DDS 규칙",
            "description": ("DDS로 UI(화면·컴포넌트·스타일·UI 문구)를 만들거나 고치기 전에 반드시 읽는 규칙. "
                            "읽는 순서 · 절대 규칙 10개 · 코드 생성 절차 · 제품 문맥(어떤 제품을 위한 시스템인지) · 디자인 금지 규칙. "
                            "작업마다 한 번이면 충분하다."),
            "inputSchema": {"type": "object", "properties": {"version": VERSION_PARAM}, "additionalProperties": False},
        },
    },
    "dds_list_docs": {
        "fn": tool_list_docs, "params": {"version"},
        "spec": {
            "name": "dds_list_docs", "title": "DDS 문서 목록",
            "description": ("DDS의 컴포넌트·기초(색·타이포·간격·문구·다국어)·가이드 문서 목록과 한 줄 설명. "
                            "어떤 컴포넌트를 쓸지 모를 때, 또는 dds_get_doc에 넣을 이름을 찾을 때 쓴다."),
            "inputSchema": {"type": "object", "properties": {"version": VERSION_PARAM}, "additionalProperties": False},
        },
    },
    "dds_get_doc": {
        "fn": lambda name, section=None, version=None: tool_get_doc(name, section, version),
        "params": {"name", "section", "version"},
        "spec": {
            "name": "dds_get_doc", "title": "DDS 문서 읽기",
            "description": ("DDS 문서 하나를 읽는다. 컴포넌트를 쓰기 전에는 section='0'으로 **§0 선택 기준**부터 읽고 "
                            "(그 컴포넌트가 맞는지 판단), 필요한 절만 골라 읽는다. 전체 문서는 길다."),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "description": "문서 이름 — 예: button, table, colors, writing, i18n, migration. 모르면 dds_list_docs"},
                    "section": {"type": "string", "description": "절 번호(예: '0', '3.2') 또는 제목 일부(예: '배치'). 생략하면 문서 전체. 못 찾으면 절 목록을 돌려준다"},
                    "version": VERSION_PARAM,
                },
                "required": ["name"], "additionalProperties": False,
            },
        },
    },
    "dds_tokens": {
        "fn": tool_tokens, "params": {"prefix", "version"},
        "spec": {
            "name": "dds_tokens", "title": "DDS 토큰",
            "description": ("DDS 디자인 토큰(CSS 변수) 이름과 라이트·다크 값. 색·간격·radius·타이포는 여기 있는 이름만 var()로 쓴다. "
                            "prefix 없이 부르면 그룹 목록(--color-bg · --space 등)을, prefix를 주면 그 그룹의 이름·값을 돌려준다. "
                            "버튼 배경은 --color-bg-interactive-*, 페이지 표면은 --color-bg-primary — 섞지 않는다."),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "prefix": {"type": "string", "description": "토큰 이름 앞부분 — 예: --color-bg-interactive, --space, --radius"},
                    "version": VERSION_PARAM,
                },
                "additionalProperties": False,
            },
        },
    },
    "dds_changelog": {
        "fn": tool_changelog, "params": {"from_version", "to_version"},
        "spec": {
            "name": "dds_changelog", "title": "DDS 변경 이력",
            "description": ("두 버전 사이에 DDS가 무엇이 바뀌었는지 — 추가 · 값 변경 · ⚠️ 코드 수정 필요. "
                            "새 버전으로 올릴지 판단할 때 쓴다. 이 툴은 읽기만 한다 — 실제로 올리는 건 사용자가 요청할 때 /dds:upgrade."),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "from_version": {"type": "string", "description": "지금 버전. 생략하면 이 프로젝트에 고정된 버전"},
                    "to_version": {"type": "string", "description": "목표 버전. 생략하면 최신"},
                },
                "additionalProperties": False,
            },
        },
    },
}

for t in TOOLS.values():
    t["spec"]["annotations"] = {"title": t["spec"]["title"], "readOnlyHint": True, "destructiveHint": False,
                                "idempotentHint": True, "openWorldHint": True}

INSTRUCTIONS = """Dongwha Design System(DDS) — 동화 사내 업무 시스템의 디자인 시스템. 모든 툴은 읽기 전용이다.
UI(화면·컴포넌트·스타일·UI 문구)를 만들거나 고칠 때 이 순서로 쓴다.
1. dds_version — 이 프로젝트에 고정된 DDS 버전 확인
2. dds_rules — 그 버전의 규칙. 작업 전에 반드시
3. dds_list_docs → dds_get_doc(이름, section='0') — 컴포넌트를 고르기 전에 §0 선택 기준부터
4. dds_tokens(prefix) — 토큰 이름은 여기 있는 것만 var()로. hex·px를 직접 쓰지 않는다
버전을 지정하지 않으면 프로젝트에 고정된 버전 기준이다. 더 새 버전에만 있는 토큰을 쓰지 않는다.
문서에 답이 없으면 지어내지 말고 [미확인: 무엇이 불명확한지]로 표시한다."""


# ── MCP(JSON-RPC) ───────────────────────────────────────────────────────

def ok(mid, result):
    return {"jsonrpc": "2.0", "id": mid, "result": result}


def err(mid, code, message):
    return {"jsonrpc": "2.0", "id": mid, "error": {"code": code, "message": message}}


def handle(msg):
    if not isinstance(msg, dict):
        return err(None, -32600, "Invalid Request")
    method, mid, params = msg.get("method"), msg.get("id"), msg.get("params") or {}
    if "id" not in msg:
        return None  # 알림(notification) — 응답하지 않는다
    if method == "initialize":
        req = params.get("protocolVersion")
        return ok(mid, {
            "protocolVersion": req if req in SUPPORTED_PROTOCOLS else FALLBACK_PROTOCOL,
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": SERVER_NAME, "title": "Dongwha Design System", "version": SERVER_VERSION},
            "instructions": INSTRUCTIONS,
        })
    if method == "ping":
        return ok(mid, {})
    if method == "tools/list":
        return ok(mid, {"tools": [t["spec"] for t in TOOLS.values()]})
    if method == "tools/call":
        name, args = params.get("name"), params.get("arguments") or {}
        tool = TOOLS.get(name)
        if not tool:
            return err(mid, -32602, f"Unknown tool: {name}")
        try:
            text = tool["fn"](**{k: v for k, v in args.items() if k in tool["params"]})
            return ok(mid, {"content": [{"type": "text", "text": text}], "isError": text.startswith("오류:")})
        except ToolError as e:
            return ok(mid, {"content": [{"type": "text", "text": f"오류: {e}"}], "isError": True})
        except Exception as e:  # 예상 못 한 오류 — 서버는 죽지 않는다
            log(f"{name} 실패: {e!r}")
            return ok(mid, {"content": [{"type": "text", "text": f"오류: 처리 중 문제가 생겼다 ({type(e).__name__}). DDS 담당자에게 알린다."}], "isError": True})
    return err(mid, -32601, f"Method not found: {method}")


def main():
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    log(f"시작 — 프로젝트 {PROJECT} · 캐시 {CACHE}")
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            resp = err(None, -32700, "Parse error")
        else:
            resp = [r for r in map(handle, msg) if r] if isinstance(msg, list) else handle(msg)
        if resp:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
