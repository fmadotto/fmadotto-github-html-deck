# Style guide

The look is GitHub's dark product UI: near-black canvas, white Mona Sans headlines, one green accent, mono labels. It should feel like a GitHub keynote, not a template. Everything here is already implemented in `assets/deck-template.html`; use its classes instead of inventing new ones, so every deck stays consistent.

## Tokens

| Token | Value | Use |
|---|---|---|
| `--bg` | `#0d1117` | slide background |
| page | `#010409` | around the slide |
| `--surf` | `#161b22` | tiles, cards |
| `--line` | `#30363d` | borders, rules |
| `--fg` | `#f0f6fc` | text |
| `--mut` | `#9198a1` | secondary text, ledes |
| `--dim` | `#6e7681` | sources, inactive crumbs |
| `--g` | `#3fb950` | the one accent: key word, numbers, active states |
| `--gd` | `#238636` | darker green fills |
| `--r` | `#ff7b72` | bad numbers, risks (use sparingly) |

The fonts are Mona Sans (variable weights 100 to 900) for everything, and `ui-monospace, SFMono-Regular, "SF Mono", Menlo` for labels, the footer, crumbs and code.

## Canvas and type

- The slide is a fixed 1280×720 canvas with padding 72 / 88 / 64. It's scaled to fit with `--s = min(w/1280, h/720) × 0.96`. Never design for responsive reflow.
- Type sizes:

  | Element | Size and weight |
  |---|---|
  | h1 | 60 / 700, letter-spacing -.025em |
  | h2 | 48 |
  | h3 | 24 |
  | `.lede` | 24, muted |
  | Divider h1 | 88 |
  | Cover h1 | 92 |

- Green goes on **one** word or number per slide, the one the audience should remember.

## Chrome (injected by the engine; don't hand-place it)

- **Section label** `.sec`: top-left, mono 13px uppercase muted, with the act number in green, e.g. `data-sec="<b>3</b> · Lead the agents"`.
- **GitHub mark**: top-right on every slide except the cover.
- **Footer**: bottom-right, mono 12px uppercase muted presenter name, then the slide number in green. The name uses the same mono font as the section label, never a script or a different size.
- **Crumb**: pills top-right for slides inside a framework walk-through (`data-row="Deliver"`, comma-separate to light up several). Rows are declared once on `<main data-rows="...">`.
- **Source line** `.src`: bottom-left, 13px dim, ends at `right:300px` so it never hits the footer. Use one short linked label ("GitHub Docs", "Octoverse 2025"), not a long credit. Cite once where the claim first appears, not on every slide that reuses it.

## Cover

- The eyebrow is just the month and year ("December 2026"). Don't repeat the title or add a subtitle there.
- The brand sits top-right: the GitHub mark plus the word "GitHub".
- The title is the thesis at 92px on 2 to 4 short lines, with one word in green.
- `.who` bottom-left: a 76px round photo (`img.me`, `clip-path:circle(46%)` trims the JPEG edge), then the name, then the role. Federico's photo is `assets/federico.jpg`; a different presenter swaps photo, name and role together.

## Layout vocabulary (classes in the template)

| Class | When |
|---|---|
| `.div` | act divider: mono kicker, 88px claim, one bridge line |
| `.agenda` | numbered act list, 30px rows with rules |
| `.hero` | one huge green number + a sentence |
| `.stats` | 3 big numbers (red = bad, `.ok` = green) |
| `.quote` | 64px blockquote + attribution, for an external voice |
| `.steps` + `.step` | 3 to 4 columns with a green top rule, a number, a title and one line |
| `.prod` + `.shot` | product slide: 430px text column with bullets, real screenshot right |
| `.tile` / `.tile.cp` | boxes for maps and recaps; `.cp` = green border = "Copilot does this" |
| `.foot-line` | one-line takeaway under the content |
| `.refs` | two-column linked resources |

Add a new class only when none fits, and add it to the template's `<style>` in the same style.

## Making slides not look AI-generated

- **One idea per slide.** If you need "and", it's two slides. Push the detail into speaker notes; the slide is a billboard.
- **Cut copy to one line per item.** If a bullet wraps to three lines, it's a paragraph. Rewrite it or move it to the notes.
- **Real screenshots, never mock UIs.** For a product slide, use the real product. Sources: the user's own screenshots, the GitHub changelog or blog images, or frames pulled from changelog MP4s (see `engine.md` → Screenshots). Crop to the part that matters.
- **Diagrams are drawn in the deck style**, as inline SVG or HTML tiles with tokens, mono labels and a green accent. Never paste a light-mode image or someone else's diagram style. If the user hands you a diagram image, redraw it.
- **Honest charts.** Real numbers with a source, axes that start at zero, no invented data points. If you lack data, use a statement slide instead of a fake chart.
- **Memes are fine for a big crowd**, one per act at most, as a full-bleed image. They must make sense on their own. If one needs context, add a single subline. Never add a "meme credit" caption or any meta text.
- **No decoration for its own sake**: no gradients, glows, emoji bullets, stock photos, icons on every bullet, or rainbow palettes.
- **Varied rhythm.** Don't make five slides in a row with the same layout.

## Motion

- `.rv` fades elements up on entry, staggered by `nth-child`. Use it on titles and blocks.
- `data-step="1..n"` builds reveal elements one per → press. Use builds for lists the speaker talks through. Never put `.rv` and `data-step` on the same element: the animation's fill-mode overrides the step opacity.
