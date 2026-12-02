#!/usr/bin/env python3
"""Print the deck's story spine: one line per slide with section, row, title and the '→ Next:' line.

Usage: outline.py DECK.html
Run this after EVERY change to a deck and read it top to bottom before reporting back.
It also flags the mechanical problems that break the flow:
  - main-story slide without speaker notes or without a '→ Next:' bridge
    (slides labelled Backup, Appendix or Resources are skipped)
  - stale 'slide NN' references in notes
It prints the agenda next to the act labels so you can check they name the same acts.
Whether each '→ Next:' really leads into the next slide is a judgment call: read it.
"""
import html, re, sys

SEC_RE = re.compile(r'<section\b((?:[^>"]|"[^"]*")*)>(.*?)</section>', re.S)


def text(s: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def attr(a: str, name: str) -> str:
    m = re.search(rf'\b{name}="([^"]*)"', a)
    return text(m.group(1)) if m else ""


def words(s: str) -> set:
    return {w for w in re.findall(r"[a-z0-9]{4,}", s.lower())}


def main(path: str) -> None:
    h = open(path).read()
    slides = []
    for a, body in SEC_RE.findall(h):
        if "slide" not in attr(a, "class").split():
            continue
        t = re.search(r"<(h1|h2|blockquote)\b[^>]*>(.*?)</\1>", body, re.S)
        n = re.search(r'<aside class="notes">(.*?)</aside>', body, re.S)
        notes = text(n.group(1)) if n else ""
        nxt = re.search(r"→ Next:\s*(.*)$", notes)
        k = re.search(r'<div class="k\b[^"]*">(.*?)</div>', body, re.S)
        slides.append(dict(sec=attr(a, "data-sec"), row=attr(a, "data-row"),
                           kicker=text(k.group(1)) if k and not attr(a, "data-sec") else "",
                           title=text(t.group(2)) if t else "(no title)",
                           notes=notes, next=nxt.group(1).strip() if nxt else "",
                           body=body))
    issues = []
    aux = re.compile(r"backup|appendix|resources", re.I)
    for i, s in enumerate(slides, 1):
        print(f"{i:02d} [{s['sec'] or '-'}]{' {'+s['row']+'}' if s['row'] else ''} {s['title']}")
        if s["next"]:
            print(f"     → {s['next']}")
        main_story = not aux.search(s["sec"] or s["kicker"])
        if main_story and not s["notes"]:
            issues.append(f"{i:02d}: no speaker notes")
        elif main_story and not s["next"] and i < len(slides) and not aux.search(slides[i]["sec"] or slides[i]["kicker"]):
            issues.append(f"{i:02d}: notes have no '→ Next:' bridge")
        for ref in re.findall(r"\bslide (\d+)\b", s["notes"], re.I):
            issues.append(f"{i:02d}: notes say 'slide {ref}'. Numbers change when slides move; name the slide instead")
    agenda = next((s for s in slides if 'class="agenda' in s["body"]), None)
    if agenda:
        items = [text(x) for x in re.findall(r"<li\b[^>]*>(?:\s*<span>[^<]*</span>)?(.*?)</li>", agenda["body"], re.S)]
        acts = []
        for s in slides:
            if s["sec"] and not aux.search(s["sec"]) and s is not agenda and s["sec"] not in acts:
                acts.append(s["sec"])
        print("\nAgenda vs act labels (must name the same acts, in the same order):")
        for k in range(max(len(items), len(acts))):
            print(f"  {items[k] if k < len(items) else '(missing)':<55} | {acts[k] if k < len(acts) else '(missing)'}")
    print("\nIssues:" if issues else "\nNo mechanical issues. Now read the spine above as the audience would.")
    for x in issues:
        print("  - " + x)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
