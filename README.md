# doubles2-skills

반복되는 일을 [Agent Skills](https://agentskills.io)로 만들어 쓰는 Claude Code 플러그인입니다.\
만든 사람의 프로필은 [Doubles2](https://github.com/Doubles2)에 있습니다.

[English](./README.en.md)

## 🧰 스킬

| 스킬 | 하는 일 |
|---|---|
| [`tstory`](./skills/tstory) | 강의 자료(PDF·PPTX)를 티스토리 원고·썸네일·본문 도식 한 세트로 만듭니다 |
| [`book-study`](./skills/book-study) | 책에 밑줄 친 사진을 읽고 노션에 복습 페이지를 만듭니다 |
| [`resume`](./skills/resume) | 채용공고에 맞춰 이력서·지원서를 쓰고 워드 양식을 서식 그대로 채웁니다 |
| [`effective-python`](./skills/effective-python) | 파이썬 코드를 『파이썬 코딩의 기술』 90가지 Better Way대로 쓰고 검토합니다 |
| [`pragmatic-programmer`](./skills/pragmatic-programmer) | 코드를 설계·리뷰할 때 『실용주의 프로그래머』 원칙(ETC·DRY·직교성·가역성 등)을 기준으로 삼습니다 |
| [`book-voice`](./skills/book-voice) | 공부한 책(실용주의 프로그래머, 파이썬 코딩의 기술, 카네기 인간관계론, 결정적 순간의 대화)에서 모은 글쓰기 동작으로, 상황에 맞게 사람이 쓴 것 같은 글을 씁니다 |
| [`git-confirm`](./skills/git-confirm) | 커밋과 푸시를 따로, 실행 직전마다 확인받고 진행합니다 |
| [`retro`](./skills/retro) | 끝낸 프로젝트를 GitHub 카드·wiki → 블로그 회고 원고 → LinkedIn 초안 순서로 남깁니다 |
| [`handoff`](./skills/handoff) | 세션을 멈출 때 인계 노트를 남기고, 다음 세션이 그 노트로 바로 이어받습니다 |
| [`productive-day`](./skills/productive-day) | 노션 「생산적인하루」로 목표 → 프로젝트 → 할 일을 세우고 매일·매주·매달 점검합니다 |

스킬마다 공통으로 따르는 판단 기준은 [`principles/`](./principles/principles.md)에 있습니다.\
세션을 시작하면 훅이 원칙 목차를 넣고, 스킬이나 원칙 파일을 고치면 틀 검사(`scripts/lint_skills.py`)가 돕니다.

## 📦 설치

Claude Code에서:

```
/plugin marketplace add Doubles2/doubles2-skills
/plugin install doubles2-skills@doubles2
```

새 버전을 받으려면 `claude plugin marketplace update doubles2`와 `claude plugin update doubles2-skills@doubles2`를 실행하고 Claude Code를 다시 켭니다.

스킬을 고칠 컴퓨터에서만 clone하면 됩니다. `tstory`와 `resume`은 이 clone 경로의 스크립트를 씁니다.

```bash
git clone https://github.com/Doubles2/doubles2-skills.git ~/code/doubles2-skills
```

## 📚 위키

작업하며 해결한 문제와 배운 것을 [`wiki/`](./wiki/index.md)에 쌓습니다.

## 📁 구조

```
skills/       스킬 (한 폴더에 하나)
principles/   스킬이 공통으로 따르는 원칙
hooks/        세션 시작 원칙 주입, 파일 수정 뒤 틀 검사
scripts/      lint_skills.py(틀 검사), audit.py(가지치기 후보)
wiki/         해결 기록·개념·도구 노하우
```

[MIT](./LICENSE)
