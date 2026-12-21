#!/usr/bin/env bash
# Codex·Antigravity가 Claude Code와 같은 스킬·규칙을 보게 링크를 건다. 다시 실행해도 된다.
#
# 기준은 언제나 Claude Code다. 링크는 작업 저장소가 아니라 Claude Code에 설치된
# doubles2 플러그인 사본(SRC)을 가리킨다. 그래서 커밋·푸시하고 Claude Code가 플러그인을
# 업데이트해야 Codex·Antigravity에도 보인다.
#
#   ~/.agents/skills/<스킬>  → SRC/skills/<스킬>               두 도구 공통 스킬 폴더
#   ~/.codex/AGENTS.md       → SRC/agents/global-AGENTS.md     Codex 전역 지침
#   ~/.gemini/AGENTS.md      → SRC/agents/global-AGENTS.md     Antigravity 전역 지침
#
# 같은 자리에 이 스크립트가 걸지 않은 파일·폴더가 있으면 건드리지 않고 알린다.
# 플러그인에서 사라진 스킬의 링크는 지운다. --remove 는 이 스크립트가 건 링크만 지운다.
# 새 스킬이 생겼거나 Codex·Antigravity를 새로 설치했으면 다시 실행한다.
set -euo pipefail

SRC="${DOUBLES2_SRC:-$HOME/.claude/plugins/marketplaces/doubles2}"
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"   # 예전 판이 작업 저장소에 건 링크도 내 것으로 본다
SKILLS_DIR="$HOME/.agents/skills"
RULES_SRC="$SRC/agents/global-AGENTS.md"
RULE_TARGETS=("$HOME/.codex/AGENTS.md" "$HOME/.gemini/AGENTS.md")

linked=0 kept=0 skipped=0 removed=0

ours() { # 이 스크립트가 건 링크인가
  [ -L "$1" ] || return 1
  case "$(readlink "$1")" in "$SRC"/* | "$REPO"/*) return 0 ;; esac
  return 1
}

drop() { rm "$1"; echo "지움: $1"; removed=$((removed + 1)); }

link_one() { # $1 원본, $2 링크 자리
  local src="$1" dst="$2"
  if ours "$dst"; then
    if [ "$(readlink "$dst")" = "$src" ]; then kept=$((kept + 1)); return; fi
    rm "$dst"
  elif [ -e "$dst" ] || [ -L "$dst" ]; then
    echo "건너뜀: $dst (이 스크립트가 걸지 않은 파일·폴더가 이미 있다)"
    skipped=$((skipped + 1)); return
  fi
  mkdir -p "$(dirname "$dst")"
  ln -s "$src" "$dst"
  echo "링크: $dst → $src"
  linked=$((linked + 1))
}

if [ "${1:-}" = "--remove" ]; then
  for dst in "$SKILLS_DIR"/* "${RULE_TARGETS[@]}"; do if ours "$dst"; then drop "$dst"; fi; done
  echo "지운 링크 ${removed}개"
  exit 0
fi

if [ ! -d "$SRC/skills" ]; then
  echo "Claude Code에 doubles2 플러그인이 없다($SRC). Claude Code에서 플러그인을 먼저 설치한 뒤 다시 실행한다." >&2
  exit 1
fi

# 스킬: 플러그인에 있는 것은 걸고, 플러그인에서 사라진 것은 지운다
for skill in "$SRC"/skills/*/; do
  skill="${skill%/}"
  if [ -f "$skill/SKILL.md" ]; then link_one "$skill" "$SKILLS_DIR/$(basename "$skill")"; fi
done
for dst in "$SKILLS_DIR"/*; do
  if ours "$dst" && [ ! -f "$dst/SKILL.md" ]; then drop "$dst"; fi
done

# 전역 지침: 플러그인에 아직 없으면(푸시·업데이트 전) 걸지 않는다
if [ -f "$RULES_SRC" ]; then
  for dst in "${RULE_TARGETS[@]}"; do link_one "$RULES_SRC" "$dst"; done
else
  echo "알림: 설치된 플러그인에 agents/global-AGENTS.md가 아직 없다. Claude Code 플러그인을 업데이트한 뒤 다시 실행한다."
  for dst in "${RULE_TARGETS[@]}"; do if ours "$dst"; then drop "$dst"; fi; done
fi

echo "새 링크 ${linked}개, 이미 있음 ${kept}개, 지움 ${removed}개, 건너뜀 ${skipped}개"
[ "$skipped" -eq 0 ]
