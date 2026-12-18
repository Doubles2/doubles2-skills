---
tags: [tistory, github-actions, rss, 브랜딩]
updated: 2026-12-09
sources: [scripts/update_blog_index.py, .github/workflows/blog.yml, brand.md]
---
# 블로그 글을 GitHub README에 자동으로 잇기

Tistory Open API는 2024년에 종료됐다. 공개 RSS(`/rss`)는 살아 있으므로, GitHub Actions가 매일 RSS를 읽어 README의 "최근 블로그 글"을 갱신한다.

## 구조
- `scripts/update_blog_index.py` — RSS 최근 5개를 README.md·README.en.md의 `<!-- BLOG:START -->` ~ `<!-- BLOG:END -->` 사이에 쓴다. RSS 주소는 `brand.md`의 Tistory 링크에서 만든다.
- `.github/workflows/blog.yml` — 매일 07:00 KST에 돌고, 바뀐 게 있을 때만 커밋한다. 수동 실행은 Actions 탭의 `Run workflow`.

## 쓰는 법
```bash
python3 -I scripts/update_blog_index.py           # 지금 바로 갱신
python3 -I scripts/update_blog_index.py --check   # 갱신이 필요한지만 (종료 코드 1이면 필요)
```

## 주의
- Action이 원격 main에 커밋하므로, 로컬에서 push하기 전에 `git pull --rebase`가 필요할 때가 있다 → [[git-push-rejected-remote-ahead]]
- RSS는 최근 10개만 준다. 목록은 5개만 쓴다.
- 반대 방향(블로그 → GitHub 링크)은 글 하단 🔗 브릿지 문구가 맡는다(tstory 스킬, `brand.md` 6번).

## 관련
- [[tistory-rss-double-escaped-title]]
