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

### 4. Markdown
- Lesson: https://www.boot.dev/lessons/a4ce7d19-ffe6-4bc2-91ff-7b3993587dbf
- Status: read (browser-only, no CLI test)
- The SSG's main job: turn Markdown files into HTML. Input: `content/*.md`, output: `public/*.html`.

### 5. Cheat Sheet
- Lesson: https://www.boot.dev/lessons/220f456c-ad0b-4455-a236-31f4ebab3bc5
- Status: read (browser-only, no CLI test)
- Syntax reference to keep handy: headings `#`, bold `**`, italics `_`, links `[text](url)`, images `![alt](url)`, `-` lists, `1.` ordered lists, `>` quotes, triple-backtick code blocks.

### 6. Architecture
- Lesson: https://www.boot.dev/lessons/6c2c490e-bab6-4a96-9392-fd4621f084bb
- Status: read (browser-only, no CLI test)
- Flow: `content/*.md` + root `template.html` → Python in `src/` → `public/*.html` → `python3 -m http.server 8888`.
- Generator runtime order: wipe `public/`, copy static assets, generate one HTML page per Markdown file (split into blocks → HTMLNode trees → inline TextNodes → HTMLNodes), wrap all nodes in a parent, recursively `to_html()`, inject into template, write files.
- Build order is *not* runtime order: solve pieces with unit tests first, assemble at the end.

Note: lessons 4–6 have no CLI test (`bootdev run` reports "unsupported lesson type"); click Next in the browser to mark them complete on the account the CLI is logged into (@nearpizza87).

## Chapter 2 — Nodes

### 1. TextNode ✅
- `main.sh` runs `python3 src/main.py`; `src/main.py` prints a dummy TextNode.
- `src/textnode.py`: `TextType` enum (text/bold/italic/code/link/image) + `TextNode(text, text_type, url=None)` with `__eq__` and `__repr__` (uses `text_type.value`).
- Removed the HTML/CSS from `public/` (no longer needed).

### 2. TextNode Tests ✅
- `test.sh` runs `python3 -m unittest discover -s src`; `src/test_textnode.py` covers equality and repr.

### 3. HTMLNode ✅
- `src/htmlnode.py`: `HTMLNode(tag=None, value=None, children=None, props=None)`, `to_html()` raises `NotImplementedError`, `props_to_html()` emits ` key="value"` pairs with leading spaces, `__repr__`.

### 4. LeafNode ✅
- `src/leafnode.py`: requires tag + value, no children; renders `<tag props>value</tag>` or raw text when tag is None; raises `ValueError` when value is None.

### 5. ParentNode ✅
- `src/parentnode.py`: requires tag + children, no value; recursive `to_html()` joins rendered children between opening/closing tags; `ValueError` on missing tag or children.

### 6. TextNode to HTMLNode ✅
- `text_node_to_html_node()` in `src/textnode.py` maps each `TextType` to a `LeafNode`: text→raw, bold→`b`, italic→`i`, code→`code`, link→`a` with `href`, image→`img` with `src`/`alt`; raises `ValueError` on unknown type.
- Test suite now has 29 tests, all passing.

## Chapter 3 — Inline

### 1. Split Delimiter ✅
- `src/inline_markdown.py`: `split_nodes_delimiter(old_nodes, delimiter, text_type)` splits only `TextType.TEXT` nodes, passes others through, raises `ValueError` on unclosed delimiter, skips empty sections.

### 2. Regex ✅
- Read-only lesson (no CLI test). Useful patterns: `re.findall(r"\d{3}-\d{3}-\d{4}", ...)`, capture groups `(.*?)`, negative lookbehind `(?<!!)`.

### 3. Extract Links ✅
- `extract_markdown_images(text)` → `re.findall(r"!\[(.*?)\]\((.*?)\)", text)`
- `extract_markdown_links(text)` → `re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)` (negative lookbehind excludes images).

### 4. Split Images and Links ✅
- `split_nodes_image` / `split_nodes_link` share a helper that partitions on each `[alt](url)` or `![alt](url)` match, emitting TEXT/IMAGE/LINK nodes in order.

### 5. Text to TextNodes ✅
- `text_to_textnodes(text)` chains: images → links → `**bold**` → `_italic_` → `` `code` ``. Splitting images/links first protects their contents from delimiter splitting.
- Test suite now has 47 tests, all passing.

## Chapter 4 — Blocks

### 1. Split Blocks ✅
- `src/blocks.py`: `markdown_to_blocks(markdown)` splits on `\n\n`, strips each block, drops empty ones.

### 2. Block Types ✅
- `BlockType` enum: paragraph / heading / code / quote / unordered_list / ordered_list.
- `block_to_block_type(block)`: heading is 1–6 `#` + space; code must start with "```\n" and end with "```"; quote lines start with `>`; UL lines start with `- `; OL lines must start at 1 and increment by 1.

### 3. Block to HTML ✅
- `markdown_to_html_node(markdown)` splits blocks, converts each via type-specific helper, and wraps all in a root `ParentNode("div", ...)`.
- `text_to_children(text)` reuses `text_to_textnodes()` + `text_node_to_html_node()`.
- Paragraph lines joined with spaces; code blocks skip inline parsing (`block[4:-3]` keeps the trailing newline); quote strips `>`; lists build `li` children.
- Test suite now has 69 tests, all passing.

## Chapter 5 — Website

### 1. Copy Static ✅
- `static/` holds `index.css` and `images/tolkien.png`; `src/copy_static.py::copy_contents` recursively wipes the destination and copies everything.
- `public/` added to `.gitignore` (later removed when output moved to `docs/`).

### 2. Generate Page ✅
- `extract_title()` in `src/blocks.py`; `template.html` and `content/index.md` added.
- `src/generate_page.py::generate_page()` reads markdown + template, renders HTML, injects title/content, writes output.
- `main.sh` now generates the site then serves it with `python3 -m http.server 8888 --bind ::`.

### 3. More Pages ✅
- Added `content/blog/{glorfindel,tom,majesty}/index.md`, `content/contact/index.md`, and three images in `static/images/`.

### 4. Generate Pages Recursively ✅
- `generate_pages_recursive()` crawls `content/` and mirrors the tree into the output directory with `.md` → `.html`.

### 5. Deploy to the Internet ✅
- `main.py` takes optional basepath from `sys.argv[1]` (default `/`); links/srcs prefixed with it.
- `build.sh` runs `python3 src/main.py "/bootdev-ssg-python/"`; output dir is `docs/` (committed, serves as GitHub Pages source), not `public/`.
- Repo made public; GitHub Pages enabled from `main` / `docs`.
- Live site: https://winstoncheong.github.io/bootdev-ssg-python/
- CLI `base_url` pointed at live URL for the tests, then reset.

### 6. Submit Your Repository! ✅ (code done; browser submission pending)
- Read-only/browser-only lesson: submit https://github.com/winstoncheong/bootdev-ssg-python in the browser to complete it.
- Course complete: 26 lessons, 73 unit tests passing, site deployed.
