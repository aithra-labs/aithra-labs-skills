---
name: share-md
description: Compress and share markdown files as shareable md.aithra.dev URLs
---

# Share Markdown

Compress a markdown file into a URL-safe, base64-encoded string and generate a shareable link on `md.aithra.dev`.

## When to Use

Use this skill when the user wants to:
- Share a rendered markdown document via a single URL
- Create a portable, self-contained link to a markdown file
- Generate a preview link for a `.md` file without hosting it

## How It Works

1. The markdown file content is read as UTF-8 text
2. The content is compressed using zlib raw deflate (max compression, level 9)
3. The compressed bytes are encoded as URL-safe base64 (no padding)
4. The encoded string is appended to `https://md.aithra.dev/#/` to form the shareable URL

## Usage

### Prerequisites
- Python 3.6 or later

### Steps

1. Run the encode script with the path to a markdown file:

```bash
python3 scripts/encode.py <path-to-markdown-file>
```

2. The script outputs a shareable URL to stdout:

```
https://md.aithra.dev/#/<encoded-data>
```

3. Open this URL in any browser to view the rendered markdown.

### Example

```bash
python3 scripts/encode.py ~/Documents/notes.md
# Output: https://md.aithra.dev/#/eJzLSM3JyVcoy...
```

## Files

| File | Description |
|---|---|
| `scripts/encode.py` | Python script that compresses and encodes a markdown file into a shareable URL |
