---
tags: [tistory, rss, python, html]
updated: 2026-12-09
sources: [scripts/update_blog_index.py]
---
# Tistory RSS 제목에 `&mdash;`가 그대로 찍힐 때

Tistory RSS의 `<title>`은 HTML 엔티티가 한 번 더 이스케이프되어 있다. XML 파서로 읽은 뒤 `html.unescape()`를 한 번 더 해야 한다.

## 증상
README에 블로그 글 제목을 넣었더니 `Tracking URI와 Experiment &mdash; 기록하기 전에…`처럼 엔티티가 그대로 보인다.

## 원인
RSS 원문이 `&amp;mdash;`다. XML 파서는 `&amp;` → `&`까지만 풀어서 `&mdash;`가 남는다.

## 해결
```python
import html
import xml.etree.ElementTree as ET

title = html.unescape(item.findtext("title", ""))  # &mdash; → —
```
제목에 `[시리즈 #N]`처럼 대괄호가 있으면 마크다운 링크 텍스트 안에서 `\[` `\]`로 바꿔 넣는다.

## 다시 안 겪으려면
`scripts/update_blog_index.py`가 둘 다 처리한다. 다른 곳에서 RSS를 쓰면 이 함수를 가져다 쓴다.

## 관련
- [[tistory-to-github-readme]]
