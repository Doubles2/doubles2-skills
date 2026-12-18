---
tags: [git, push, rebase]
updated: 2026-12-09
sources: [Notion DoubleS2/Git "Add & Commit 후 취소하기", "내 Push 후 누가 Push했고…"]
---
# 동료가 먼저 push해서 내 push가 거절될 때

커밋까지 끝냈는데 원격이 앞서 있어 push가 거절되면, 내 커밋을 원격 위로 옮겨 놓고(rebase) 다시 push한다.

## 증상
- 동료가 push한 줄 모르고 작업해 add·commit까지 했다.
- `git push`가 `rejected (fetch first)` / `non-fast-forward`로 거절된다.

## 원인
내 로컬 main과 원격 main이 갈라졌다. 원격에 있는 동료 커밋이 내 로컬에 없어서, 그대로 올리면 동료 커밋을 덮어쓰게 되므로 git이 막는다.

## 해결

**방법 1 — rebase로 내 커밋을 원격 위에 다시 쌓기 (기본)**
```bash
git pull --rebase origin main
# 충돌이 나면: 파일을 고치고 → git add <파일> → git rebase --continue
git push origin main
```
내 커밋만 원격 커밋 뒤에 붙어 올라간다. 동료와 같은 파일을 건드리지 않았다면 충돌 없이 끝난다.

**방법 2 — 커밋을 풀었다가 다시 만들기**
```bash
git reset --mixed HEAD~2   # 마지막 커밋 2개를 취소, 변경 내용은 작업 폴더에 남는다
git pull origin main       # 원격과 맞춘 뒤
git add … && git commit …  # 다시 커밋
```
`--mixed`는 커밋만 없애고 내용은 지우지 않는다. `git status`에 `M`(수정됨)으로 다시 보인다.
커밋 메시지를 다시 쓰고 싶거나 커밋을 합치고 싶을 때 쓴다.

## 다시 안 겪으려면
- 작업 시작 전에 `git pull --rebase`를 먼저 한다.
- push 전에 `git fetch && git status -sb`로 `behind`가 있는지 본다(git-confirm 스킬의 푸시 절차가 이걸 한다).
- `reset --hard`는 쓰지 않는다. 내용까지 지운다.

## 관련
- [[new-computer-setup]]
