#!/usr/bin/env python3
"""DDS MCP 서버 시험 — AI 대신 MCP 메시지를 보내 보고 응답을 확인한다.

    python3 mcp/dds-server/test_server.py

임시 폴더에 'DDS v2.4.0을 쓰는 가짜 프로젝트'를 만들고, 서버를 띄워 툴을 하나씩 부른다.
네트워크(github.com)가 필요하다. 실제 프로젝트나 캐시(~/.cache/dds-mcp)는 건드리지 않는다.
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

SERVER = Path(__file__).with_name("server.py")
work = Path(tempfile.mkdtemp(prefix="dds-mcp-test-"))
project = work / "project"
(project / "src" / "styles" / "dds").mkdir(parents=True)
(project / "src" / "styles" / "dds" / "DDS_VERSION").write_text("2.4.0\n", encoding="utf-8")
subprocess.run(["git", "init", "-q", str(project)], check=True)

env = {**os.environ, "CLAUDE_PROJECT_DIR": str(project), "DDS_MCP_CACHE": str(work / "cache")}
proc = subprocess.Popen([sys.executable, str(SERVER)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                        stderr=subprocess.DEVNULL, text=True, encoding="utf-8", env=env, cwd=project)
_id = 0
passed = failed = 0


def send(method, params=None, notify=False):
    global _id
    msg = {"jsonrpc": "2.0", "method": method}
    if params is not None:
        msg["params"] = params
    if not notify:
        _id += 1
        msg["id"] = _id
    proc.stdin.write(json.dumps(msg, ensure_ascii=False) + "\n")
    proc.stdin.flush()
    return None if notify else json.loads(proc.stdout.readline())


def call(tool, **args):
    r = send("tools/call", {"name": tool, "arguments": args})["result"]
    return r["content"][0]["text"], r.get("isError", False)


def check(label, cond, detail=""):
    global passed, failed
    passed, failed = passed + bool(cond), failed + (not cond)
    print(f"  {'✓' if cond else '✗'} {label}" + (f" — {detail}" if detail and not cond else ""))


print("1. 연결 (initialize)")
r = send("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "test", "version": "0"}})["result"]
send("notifications/initialized", notify=True)
check("프로토콜 버전 합의", r["protocolVersion"] == "2025-06-18")
check("서버 이름 dds", r["serverInfo"]["name"] == "dds")
check("사용 안내(instructions) 있음", "dds_rules" in r.get("instructions", ""))

print("2. 툴 목록 (tools/list)")
tools = send("tools/list")["result"]["tools"]
names = [t["name"] for t in tools]
check("툴 6개, 전부 dds_ 접두어", len(tools) == 6 and all(n.startswith("dds_") for n in names), str(names))
check("전부 읽기 전용(readOnlyHint)", all(t["annotations"]["readOnlyHint"] for t in tools))

print("3. dds_version — 프로젝트는 v2.4.0 고정")
t, e = call("dds_version")
check("v2.4.0 고정을 알아봄", "v2.4.0" in t and "DDS_VERSION" in t, t[:200])
check("새 버전 있음", "새 버전 있음" in t, t[:300])
check("⚠️ 코드 수정 필요 버전(v2.5.0) 안내", "코드 수정이 필요한" in t and "v2.5.0" in t, t[-400:])

print("4. dds_rules — 고정 버전(v2.4.0)엔 규칙 문서가 없음 → 최신 규칙 + 경고")
t, e = call("dds_rules")
check("v2.4.0 기준", t.startswith("# DDS v2.4.0 규칙"), t[:80])
check("최신 규칙으로 대체했다고 알림", "규칙 문서(AGENTS.md)가 없어" in t)
check("절대 규칙 포함", "절대 규칙" in t)

print("5. dds_rules(version=2.5.0) — 제품 문맥·금지 규칙까지")
t, e = call("dds_rules", version="2.5.0")
check("제품 문맥 포함", "제품 문맥" in t)
check("금지 규칙 포함", "디자인 금지 규칙" in t)
check("문서 편집·릴리스 절차는 제외 (AI에 필요 없는 부분)", "새 버전 내기" not in t)

print("6. dds_list_docs")
t, e = call("dds_list_docs", version="2.5.0")
check("button · colors 포함", "`button`" in t and "`colors`" in t)

print("7. dds_get_doc — §0 선택 기준만")
t, e = call("dds_get_doc", name="button", section="0", version="2.5.0")
check("§0 선택 기준 반환", "선택 기준" in t and "## 1." not in t, t[:200])
t, e = call("dds_get_doc", name="button", section="없는절", version="2.5.0")
check("없는 절 → 절 목록 안내", e and "이 문서의 절" in t)
t, e = call("dds_get_doc", name="../../etc/passwd")
check("경로 조작 차단", e)

print("8. dds_tokens")
t, e = call("dds_tokens", version="2.5.0")
check("prefix 없음 → 그룹 목록", "--color-bg" in t and "prefix" in t)
t, e = call("dds_tokens", prefix="--color-bg-interactive-primary", version="2.5.0")
check("버튼 green #14bc62", "#14bc62" in t, t[-300:])
t, e = call("dds_tokens", prefix="--color-text-warning")
check("v2.4.0 warning #806108 (대비 수정 후)", "#806108" in t, t[-200:])
t, e = call("dds_tokens", prefix="--color-text-warning", version="2.3.0")
check("v2.3.0 warning #e0b20f (수정 전)", "#e0b20f" in t, t[-200:])
t, e = call("dds_tokens", prefix="--color-bg-secondary", version="2.5.0")
check("다크 값 분리 (#fafafa / #171717)", "#fafafa" in t and "#171717" in t, t[-200:])

print("9. dds_changelog — v2.4.0 → 최신")
t, e = call("dds_changelog")
check("v2.5.0 변경 포함", "[2.5.0]" in t)
check("⚠️ 코드 수정 필요 강조", "코드 수정이 필요한 버전" in t)

print("10. 오류 처리")
t, e = call("dds_rules", version="9.9.9")
check("없는 버전 → 있는 버전 안내", e and "v2.5.0" in t)
r = send("tools/call", {"name": "dds_delete_everything", "arguments": {}})
check("없는 툴 → 오류", "error" in r)

proc.stdin.close()
proc.wait(timeout=10)
print(f"\n결과: {passed}개 통과 · {failed}개 실패   (임시 폴더: {work})")
sys.exit(1 if failed else 0)
