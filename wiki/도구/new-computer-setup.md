---
tags: [claude-code, plugin, setup]
updated: 2026-12-19
sources: [Notion DoubleS2/Git "새 컴퓨터에서 세팅하기", README.md]
---
# 새 컴퓨터에서 두 저장소와 스킬 세팅하기

스킬은 플러그인으로 설치하고, 고칠 컴퓨터에서만 두 저장소를 clone한다. 개인 자료(`private/`)는 메인 Mac에만 있다.

| 저장소 | clone 위치 | 담긴 것 |
|---|---|---|
| Doubles2/doubles2-skills | `~/code/doubles2-skills` | 스킬(플러그인), 원칙, 훅, wiki |
| Doubles2/Doubles2 (홈 레포, 프로필) | `~/code/doubles2` | 프로필 README, `brand.md`, `projects/`, `private/` |

## 1. clone (스킬을 고칠 컴퓨터만)
```bash
git clone https://github.com/Doubles2/doubles2-skills.git ~/code/doubles2-skills
git clone https://github.com/Doubles2/Doubles2.git ~/code/doubles2
```
경로는 꼭 이대로. `tstory`·`resume`은 `~/code/doubles2-skills`의 스크립트를 쓰고, `retro`·`handoff`·`productive-day`·`resume`은 홈 레포의 `brand.md`·`private/`를 읽는다.

## 2. 내 스킬 설치 (Claude Code 안에서)
```
/plugin marketplace add Doubles2/doubles2-skills
/plugin install doubles2-skills@doubles2
```
push한 뒤 새 버전을 받으려면:
```bash
claude plugin marketplace update doubles2
claude plugin update doubles2-skills@doubles2
```
그리고 Claude Code를 다시 켠다.

예전에 `Doubles2/Doubles2`로 마켓플레이스를 등록한 컴퓨터는 한 번 바꿔 등록한다(2026-12-19 저장소 분리).
```
/plugin marketplace remove doubles2
/plugin marketplace add Doubles2/doubles2-skills
/plugin install doubles2-skills@doubles2
```

## 3. 외부 스킬
`~/code/doubles2-skills`에서 Claude Code를 열면 `.claude/settings.json`을 보고 설치를 제안한다(addy agent-skills, karpathy-skills, code-review, eli5).
회사 전용 마켓플레이스는 메인 Mac의 `private/repos.md`를 보고 회사 컴퓨터에만 등록한다.

## 4. 개인 자료
`private/`(이력서 자료, 비공개 repo 목록, 인계 노트)는 GitHub에 없다. 없는 컴퓨터에서는 resume 스킬이 멈추고, handoff 스킬은 노트를 파일 대신 대화창에 출력한다.

## 관련
- [[git-push-rejected-remote-ahead]]
