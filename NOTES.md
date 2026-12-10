# Lesson notes

## Chapter 1 — Static Sites

### 1. Build a Static Site Generator
- Lesson: https://www.boot.dev/lessons/7d4f1f5a-215d-4dc2-ad7a-2728c23fb695
- Status: done ✅
- Concept: a static site generator turns content files (Markdown, images) into static HTML/CSS. Static sites are fast, secure, cheap to host, but have no server-side state (no logins, comments, uploads).
- Assignment: install the Boot.dev CLI and run/submit its tests to verify the environment. No code to write yet.

### 2. HTML
- Lesson: https://www.boot.dev/lessons/1e5e465e-a33a-4cf1-829b-a054a077394e
- Status: done ✅
- Created `public/index.html` with the sample HTML page (html/head/title/body/h1/p/a).
- Served it: `cd public && python3 -m http.server 8888 --bind ::` — needed `--bind ::` because `localhost` resolves to IPv6 here.
- CLI test checks `GET http://localhost:8888/` returns the page.

### 3. CSS
- Lesson: https://www.boot.dev/lessons/97743251-f8c6-4865-b6ad-82384629a73a
- Status: done ✅
- Added `public/styles.css` with the course's dark theme and linked it from `index.html` via `<link rel="stylesheet" href="/styles.css" />`.
- CLI test checks `GET http://localhost:8888/styles.css`.
