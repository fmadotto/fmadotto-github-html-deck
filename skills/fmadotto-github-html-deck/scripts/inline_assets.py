#!/usr/bin/env python3
"""Inline every local url(...) and <img src> as base64 so the deck is one file.

Usage: inline_assets.py SRC.html OUT.html
Paths are resolved relative to SRC. Remote URLs and data: URIs are left alone.
Stdlib only (PyPI is blocked on the managed Mac).
"""
import base64, mimetypes, pathlib, re, sys

mimetypes.add_type("font/woff2", ".woff2")
mimetypes.add_type("image/webp", ".webp")
mimetypes.add_type("image/svg+xml", ".svg")


def data_uri(base: pathlib.Path, ref: str) -> str:
    if ref.startswith(("data:", "http:", "https:", "#")):
        return ref
    p = (base / ref).resolve()
    if not p.exists():
        sys.exit(f"missing asset: {ref} (looked in {p})")
    mime = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    return f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"


def main(src: str, out: str) -> None:
    s = pathlib.Path(src)
    base = s.parent
    h = s.read_text()
    h = re.sub(r'url\("([^"]+)"\)', lambda m: f'url("{data_uri(base, m.group(1))}")', h)
    h = re.sub(r'(<img\b[^>]*?\ssrc=")([^"]+)(")', lambda m: m.group(1) + data_uri(base, m.group(2)) + m.group(3), h)
    pathlib.Path(out).write_text(h)
    print(f"{out}: {len(h) / 1e6:.1f} MB")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
