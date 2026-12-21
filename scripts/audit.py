#!/usr/bin/env python3
"""기억과 스킬을 가지치기할 후보를 보여 준다(로렌 탄의 meditate). 지우거나 고치지는 않는다.

사용: python3 -I scripts/audit.py [--days 60]

보는 것:
  1. Claude 메모리(~/.claude/projects/*/memory/): 오래된 파일, MEMORY.md 목차와 실제 파일의 불일치
  2. 스킬: SKILL.md 줄 수, 틀 검사(lint_skills.py) 결과
  3. principles/: 어느 스킬도 링크하지 않는 원칙
  4. 지시서 점검: 옛 모델용 지시 습관(강조어·재확인·매 단계 검사·순서 강제·생각 전부 적기)이 남은 줄
판단 기준(살릴 노트): 이게 없으면 Claude가 틀린다 / 대부분 세션에서 나온다 / 틀리면 손해가 크다.
"""
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MEM_ROOT = Path.home() / ".claude" / "projects"


def days_old(p: Path) -> int:
    return int((time.time() - p.stat().st_mtime) // 86400)


def audit_memory(limit: int) -> list[str]:
    out = []
    for mem in sorted(MEM_ROOT.glob("*/memory")):
        files = {p.name for p in mem.glob("*.md") if p.name != "MEMORY.md"}
        index = mem / "MEMORY.md"
        linked = set(re.findall(r"\]\(([^)]+\.md)\)", index.read_text(encoding="utf-8"))) if index.exists() else set()
        rows = []
        for name in sorted(files - linked):
            rows.append(f"  - 목차에 없음: {name}")
        for name in sorted(linked - files):
            rows.append(f"  - 목차에만 있음(파일 없음): {name}")
        for name in sorted(files):
            d = days_old(mem / name)
            if d >= limit:
                rows.append(f"  - {d}일 안 바뀜: {name} → 아직 맞는가? 이게 없으면 Claude가 틀리는가?")
        if rows:
            out.append(f"- {mem.parent.name} ({len(files)}개)")
            out += rows
    return out


def audit_skills() -> list[str]:
    out = []
    for md in sorted((ROOT / "skills").glob("*/SKILL.md")):
        n = md.read_text(encoding="utf-8").count("\n") + 1
        out.append(f"- {md.parent.name}: {n}줄, 마지막 수정 {days_old(md)}일 전")
    r = subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "lint_skills.py")],
                       capture_output=True, text=True, cwd=ROOT)
    out.append("- 틀 검사: " + ("통과" if r.returncode == 0 else "실패"))
    out += ["  " + line for line in r.stderr.splitlines()[1:]]
    return out


def audit_principles() -> list[str]:
    used = set()
    for md in (ROOT / "skills").glob("*/SKILL.md"):
        used |= set(re.findall(r"\[\[([\w-]+)\]\]", md.read_text(encoding="utf-8")))
    names = {p.stem for p in (ROOT / "principles").glob("*.md") if p.stem != "principles"}
    unused = sorted(names - used)
    return [f"- 어느 스킬도 링크하지 않음: {n} → 합치거나 지울 후보" for n in unused] or ["- 모든 원칙이 쓰이고 있음"]


# 옛 모델의 약점을 메우려고 넣던 지시. 최신 모델에선 비용만 늘리거나 일을 막는다(앤트로픽 랜스 마틴, 2026-12).
# 사용자 규칙·안전 규칙(git-confirm의 "반드시 다시 확인받는다" 등)은 걸려도 남긴다. 판단은 사람이 한다.
PROMPT_HABITS = {
    "강조어": r"반드시|절대(?!\s*(?:수치|경로|값))|IMPORTANT|MUST|CRITICAL|NEVER",
    "재확인": r"다시 확인하|한 번 더 확인|재확인|double-check",
    "매 단계 검사": r"매 단계|단계마다 (?:검사|확인)|every step",
    "순서 강제": r"항상 (?:이|같은) 순서|순서를 바꾸지 말",
    "생각 전부 적기": r"생각을 (?:모두|전부|빠짐없이) (?:적|써)|step[- ]by[- ]step",
}


def audit_prompts() -> list[str]:
    out = []
    files = sorted((ROOT / "skills").glob("*/SKILL.md")) + [ROOT / "CLAUDE.md", Path.home() / ".claude" / "CLAUDE.md"]
    for md in files:
        if not md.is_file():
            continue
        name = md.parent.name if md.name == "SKILL.md" else str(md).replace(str(Path.home()), "~")
        for no, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            kinds = [k for k, pat in PROMPT_HABITS.items() if re.search(pat, line)]
            if kinds:
                out.append(f"  - {name}:{no} [{'·'.join(kinds)}] {line.strip()[:70]}")
    if not out:
        return ["- 걸린 줄 없음"]
    return [f"- {len(out)}줄. 사용자 규칙·안전 규칙이면 남기고, 옛 습관이면 지운 뒤 같은 일로 전후를 비교한다"] + out


def main() -> int:
    limit = int(sys.argv[sys.argv.index("--days") + 1]) if "--days" in sys.argv else 60
    print(f"# 가지치기 후보 ({time.strftime('%Y-%m-%d')}, 기준 {limit}일)\n")
    print("## 1. Claude 메모리")
    print("\n".join(audit_memory(limit)) or "- 후보 없음")
    print("\n## 2. 스킬")
    print("\n".join(audit_skills()))
    print("\n## 3. 원칙")
    print("\n".join(audit_principles()))
    print("\n## 4. 지시서 점검")
    print("\n".join(audit_prompts()))
    print("\n지우거나 합치는 결정은 사용자가 한다. 스킬 수정은 변경안을 보여 주고 확인받는다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
