# Build a Static Site Generator in Python

Working through [Boot.dev's SSG course](https://www.boot.dev/courses/build-static-site-generator-python) from scratch.

Course structure: 5 chapters, 26 lessons.

- [x] Chapter 1 — Static Sites (6 lessons — 3 CLI lessons passed, 3 read-only)
- [x] Chapter 2 — Nodes (6 lessons — all CLI tests passed)
- [x] Chapter 3 — Inline (5 lessons — 4 CLI lessons passed, 1 read-only)
- [x] Chapter 4 — Blocks (3 lessons — all CLI tests passed)
- [x] Chapter 5 — Website (6 lessons — 5 CLI lessons passed, 1 browser submission)

Live site: https://winstoncheong.github.io/bootdev-ssg-python/

## Setup

Local dev (builds into `docs/` and serves it):

```bash
./main.sh     # generates with basepath "/" then serves http://localhost:8888
```

Production build (prefixes links for the GitHub Pages subdirectory):

```bash
./build.sh    # python3 src/main.py "/bootdev-ssg-python/"
```

Run tests: `./test.sh` (73 tests)

```bash
python3 --version   # 3.15.2
bootdev status      # logged in as @nearpizza87, CLI v1.33.1
```

## Notes

`NOTES.md` tracks each lesson as we go: what it asked for, what was built, and any gotchas.
