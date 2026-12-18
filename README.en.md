# doubles2-skills

A Claude Code plugin of [Agent Skills](https://agentskills.io) I built to handle recurring work.\
My profile is at [Doubles2](https://github.com/Doubles2). The skills are written in Korean.

[한국어](./README.md)

## 🧰 Skills

| Skill | What it does |
|---|---|
| [`tstory`](./skills/tstory) | Turns lecture material (PDF, PPTX) into a Tistory blog manuscript, thumbnail, and figures |
| [`book-study`](./skills/book-study) | Reads photos of underlined book pages and builds review pages in Notion |
| [`resume`](./skills/resume) | Tailors a resume to a job posting and fills Word application forms without breaking their formatting |
| [`effective-python`](./skills/effective-python) | Writes and reviews Python code following the 90 rules of *Effective Python* (2nd ed.) |
| [`pragmatic-programmer`](./skills/pragmatic-programmer) | Uses *The Pragmatic Programmer* principles (ETC, DRY, orthogonality, reversibility) when designing and reviewing code |
| [`book-voice`](./skills/book-voice) | Writes human-sounding prose for any situation, using writing moves collected from books the author studied (*The Pragmatic Programmer*, *Effective Python*, *How to Win Friends and Influence People*, *Crucial Conversations*) |
| [`git-confirm`](./skills/git-confirm) | Commits and pushes as separate steps, each confirmed by the user right before running |
| [`retro`](./skills/retro) | Records a finished project in order: GitHub card and wiki → blog retrospective draft → LinkedIn post draft |
| [`handoff`](./skills/handoff) | Leaves a handoff note when a session stops, so the next session picks up from it directly |
| [`productive-day`](./skills/productive-day) | Plans goals → projects → daily tasks in a Notion workspace and runs daily, weekly and monthly check-ins |

Shared decision rules for every skill live in [`principles/`](./principles/principles.md).\
A hook adds the principles index at session start, and editing a skill or principle runs the format check (`scripts/lint_skills.py`).

## 📦 Install

In Claude Code:

```
/plugin marketplace add Doubles2/doubles2-skills
/plugin install doubles2-skills@doubles2
```

To get a new version, run `claude plugin marketplace update doubles2` and `claude plugin update doubles2-skills@doubles2`, then restart Claude Code.

Clone the repository only on machines where you edit the skills. `tstory` and `resume` use scripts from this clone path.

```bash
git clone https://github.com/Doubles2/doubles2-skills.git ~/code/doubles2-skills
```

## 📚 Wiki

Problems I've solved and things I've learned are collected in [`wiki/`](./wiki/index.md) (in Korean).

## 📁 Structure

```
skills/       skills (one per folder)
principles/   shared principles the skills follow
hooks/        principles injection at session start, format check after edits
scripts/      lint_skills.py (format check), audit.py (pruning candidates)
wiki/         solved problems, concepts, tool notes
```

[MIT](./LICENSE)
