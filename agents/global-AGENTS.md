# 전역 지침 (Codex·Antigravity용) — 기준은 Claude Code 설정이다

이 파일은 규칙을 적지 않는다. 규칙의 기준은 언제나 Claude Code 쪽이고, 이 도구는 그것을 읽고 따른다.
`scripts/install_agents.sh`가 Claude Code에 설치된 doubles2 플러그인 사본의 이 파일을 `~/.codex/AGENTS.md`(Codex)와 `~/.gemini/AGENTS.md`(Antigravity)에 링크로 건다.

## 시작할 때 읽을 것

1. `~/.claude/CLAUDE.md` — 사용자의 전역 규칙. 읽고 그대로 따른다. 이 파일과 다르면 그쪽이 맞다.
2. `~/.claude/plugins/marketplaces/doubles2/principles/principles.md` — 스킬이 공통으로 따르는 원칙 목차. 판단이 필요한 작업이면 읽는다.
3. 스킬은 `~/.agents/skills/`에 있고, 각 폴더는 Claude Code가 쓰는 플러그인 사본(`~/.claude/plugins/marketplaces/doubles2/skills/<이름>`)으로 가는 링크다. 요청이 스킬 설명에 맞으면 그 `SKILL.md`를 읽고 따른다.

## Claude Code에만 있는 것을 이 도구에서 하는 법

규칙을 새로 정하는 것이 아니라, Claude Code가 도구·훅으로 하는 일을 이 도구에서 같은 결과가 나게 바꿔 읽는 표다.

| Claude Code | 이 도구에서 |
|---|---|
| Stop 훅 `~/.claude/hooks/korean-check.py`(영어로 샌 답을 잡는다) | 훅이 없으니 진행 보고와 답을 처음부터 한국어로 쓴다. 코드·명령·파일 이름·고유명사만 원래 표기 |
| 스킬 본문의 「Agent 도구」(서브에이전트) | 이 대화 맥락 없이 새로 띄운 세션이나 서브에이전트에게 맡긴다 |
| 「AskUserQuestion」 | 사용자에게 직접 묻는다 |
| 플러그인 훅의 원칙 목차 주입·스킬 파일 lint | 위 2번을 직접 읽고, 스킬·원칙 파일을 고쳤으면 저장소에서 `python3 -I scripts/lint_skills.py`를 돌린다 |
| `claude plugin eval`(스킬 평가) | 이 도구에서는 돌리지 않는다. Claude Code에서 돌린다 |

## 스킬·규칙을 고칠 때

- 고치는 곳은 작업 저장소 `~/code/doubles2-skills`다. 링크가 가리키는 플러그인 사본은 고치지 않는다(Claude Code가 업데이트할 때 덮어쓴다).
- 고친 내용은 Claude Code 플러그인이 업데이트된 뒤에야 이 도구에도 보인다. 기준이 Claude Code이기 때문이다.
