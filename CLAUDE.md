# doubles2-skills — 스킬 저장소

이 저장소는 내가 만들어 쓰는 Claude Code 스킬을 담은 플러그인이다. 이 repo 자체가 플러그인 마켓플레이스(`doubles2`)이고, 플러그인 이름은 `doubles2-skills`다.
노하우 위키는 공개하지 않는다. 홈 레포의 비공개 폴더 `~/code/doubles2/private/wiki/`에 있다(GitHub에 없음).

로컬 위치는 어느 컴퓨터에서든 `~/code/doubles2-skills`로 고정한다(tstory·resume이 이 경로의 스크립트를 쓴다).
나머지 스킬은 플러그인 안의 원칙·스크립트를 스킬 폴더 기준 경로로 읽는다. 본문에 clone 경로를 쓰지 않는다(lint가 잡는다).

프로필·포트폴리오와 개인 자료는 **홈 레포**(Doubles2/Doubles2, `~/code/doubles2`)에 있다. 스킬이 말하는 「홈 레포」는 그 저장소다.
`brand.md`(공개 기준·소개·링크), `projects/`, `private/`(이력서 자료, 인계 노트, 노션 id)를 스킬이 거기서 읽는다.

## 폴더 지도

| 경로 | 내용 |
|---|---|
| `skills/<이름>/SKILL.md` | 내 스킬. 한 폴더에 스킬 하나. 하위 분류 폴더를 만들지 않는다 |
| `principles/` | 스킬이 공통으로 따르는 원칙. 목차는 `principles/principles.md` |
| `scripts/` | `lint_skills.py`(스킬 틀 검사), `audit.py`(기억·스킬 가지치기 후보), `install_agents.sh`(Codex·Antigravity용 링크 걸기, `--remove`로 해제) |
| `hooks/` | 플러그인 훅. 세션 시작 때 원칙 목차를 넣고(`inject-principles.sh`), 스킬·원칙 파일을 고치면 `lint_skills.py`가 돈다 |
| `evals/` | 스킬 평가 세트. `claude plugin eval`로 돌린다. 스킬을 고치면 전후로 돌려 비교한다 |
| `agents/` | Codex·Antigravity 전역 지침(`global-AGENTS.md`). 규칙은 적지 않고 `~/.claude/CLAUDE.md`를 읽게 한다. 기준은 Claude Code다: `install_agents.sh`가 작업 저장소가 아니라 Claude Code에 설치된 플러그인 사본(`~/.claude/plugins/marketplaces/doubles2`)의 스킬·지침을 `~/.agents/skills/`·`~/.codex/AGENTS.md`·`~/.gemini/AGENTS.md`에 링크한다 |
| `docs/` | 스킬 설명서가 쓰는 이미지 |
| `.claude-plugin/` | 플러그인(`plugin.json`)·마켓플레이스(`marketplace.json`) 매니페스트 |
| `.claude/settings.json` | 받아 쓰는 외부 스킬 마켓플레이스 목록 |

## 규칙

- **이 repo는 공개다.** 이력서·연봉·연락처, 회사 업무 사례, 회사 내부 코드·데이터·주소는 홈 레포 `private/`에만 둔다.
  커밋 전에 회사명이 들어간 파일, `.env`, 키, 데이터 파일이 섞이지 않았는지 확인한다.
- **질문을 받거나 작업을 시작하면 `~/code/doubles2/private/wiki/index.md`를 먼저 본다**(그 폴더가 있는 컴퓨터에서만). 이미 해결한 문제를 다시 풀지 않는다.
- **스킬은 Step 1에서 `principles/principles.md`와 링크된 원칙을 새로 읽는다.** 스킬끼리 판단 기준을 여기 한 곳에서 맞춘다. 원칙 한 줄 목차는 SessionStart 훅이 모든 세션에 넣는다.
- **작업을 마치면 배운 것을 남긴다.** 해결한 문제는 비공개 wiki에, 반복되는 절차는 스킬로 만든다.
- **스킬을 고치면 커밋 후 push해야** 다른 컴퓨터의 플러그인에 반영된다.
- **커밋과 push는 따로 하고, 각각 실행 전에 사용자에게 다시 확인한다**(`skills/git-confirm`). repo 생성·삭제·이름 변경도 먼저 확인한다.
- 외부 스킬은 파일을 복사해 오지 않는다. `.claude/settings.json`에 마켓플레이스만 등록한다.

## 스킬 세 층 (로렌 탄 방식)

| 층 | 스킬 | 도는 방식 |
|---|---|---|
| 1층 기억·배움 | `book-study` + `principles/` | SessionStart 훅이 원칙 목차를 넣는다. 배운 것은 book-study Step 4 라우팅(reflect)으로, 가지치기는 `scripts/audit.py`(meditate)로. 훅이 틀을 검사한다 |
| 2층 작업 | `pragmatic-programmer` · `effective-python` · `book-voice` | description 트리거로 자동 호출. 파이썬이면 앞의 둘을 함께 쓴다. 버그는 pragmatic-programmer의 디버깅 순서 |
| 작업 마무리 | `retro` · `handoff` | 끝낸 일은 retro가 GitHub → Tistory 원고 → LinkedIn 초안 순서로 남기고, 멈춘 일은 handoff가 홈 레포 `private/handoffs/`에 넘긴다 |
| 3층 관문 | 각 스킬의 끝맺음 검사 → `git-confirm` | 작성 → 검사(check.sh·점검표) → 커밋이 필요하면 git-confirm에서 멈춘다 |

`tstory`·`resume`은 이 틀 밖이다(`scripts/lint_skills.py`의 SKIP). 한 달에 한 번쯤 `python3 -I scripts/audit.py`로 가지치기 후보를 본다.
