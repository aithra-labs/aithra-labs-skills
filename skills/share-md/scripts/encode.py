#!/usr/bin/env python3
"""Compress a markdown file and output a shareable md.aithra.dev URL."""

import sys
import zlib
import base64


def to_url_safe_base64(data: bytes) -> str:
    """Encode bytes to URL-safe base64 without padding."""
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def encode_markdown(file_path: str) -> str:
    """Read a markdown file, compress it, and return a shareable URL."""
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    content_bytes = content.encode("utf-8")
    # Raw deflate (max compression) — strip zlib header (2 bytes) and checksum (4 bytes)
    compressed = zlib.compress(content_bytes, 9)[2:-4]
    encoded = to_url_safe_base64(compressed)
    return f"https://md.aithra.dev/#/{encoded}"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <markdown-file>", file=sys.stderr)
        sys.exit(1)

    url = encode_markdown(sys.argv[1])
    print(url)
