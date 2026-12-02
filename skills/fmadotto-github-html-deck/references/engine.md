# Engine, presenting and verification

## Engine (in `assets/deck-template.html`)

- Each `<section class="slide">` inside `<main id="deck">` is a slide. On load, the JS:
  - wraps each slide in a `.frame`;
  - injects the GitHub mark, the footer (`<body data-presenter="Name">` plus the slide number), the `.sec` label from `data-sec`, and the crumb from `data-row` / `main[data-rows]`.
- Navigation keys:

  | Key | Action |
  |---|---|
  | → / Space / PgDn | next build step, then next slide |
  | ← / PgUp | previous slide |
  | Home / End | first or last slide |
  | Digits | jump to that slide (450ms buffer) |
  | G | overview grid (click a slide to jump, Esc to leave) |
  | F | fullscreen |
  | N | notes panel inside the deck (rehearsal only) |
  | P | presenter window |

- The URL hash tracks the slide (`deck.html#12`), so links and refreshes land on the right slide.
- Print and PDF: `@page 1280×720`, one slide per page, chrome hidden, builds shown. Use Chrome → Print → Save as PDF with margins set to none.
- **Speaker notes:** `<aside class="notes">` inside each slide is hidden on the slide.
  - Write what to say, plus the detail cut from the slide.
  - Write it as prose, not bullets, with links as `<a>`.
  - End every main-story note with `→ Next: <spoken bridge>`.
  - Don't write "slide 12" in notes; numbers change when slides move.

## Presenter window (P)

`window.open('', 'deck-presenter')` creates an about:blank window and `document.write`s a small dark page into it. It shows:

- the slide counter and a timer (R resets it);
- the current title;
- the notes;
- "Next: <next title>".

Because about:blank inherits the opener's origin, the deck drives that window's DOM directly. This also works from `file://`, where `BroadcastChannel` and `localStorage` messaging are unreliable, so don't "upgrade" it to those. Arrow keys work in both windows. If the popup is blocked, allow popups for the file.

**How to present without showing the notes:**

1. Open the deck in Chrome and press P. Drag the presenter window to the laptop screen.
2. Click the slides window and press F to go fullscreen, on the external screen or projector.
3. On Teams or Zoom, share **that window only**, never the whole screen.
4. Drive from either window with the arrow keys.

Rehearse once on two screens before a real session. The N key notes panel is only for solo rehearsal: it's part of the slide window and would be shared.

Fallbacks: export to PDF (above), or convert to PowerPoint if the event requires it.

## Files and folders

- One folder per deck: `html/YYYYMM-topic/YYYYMM-topic.html`, e.g. `html/202612-copilot/`. A recurring refresh (e.g. monthly) is a new folder, not an edit of the previous one. Material for one specific customer call uses the exact call date: `YYYYMMDD-customer`, e.g. `demos/20261202-convatec/`.
- Optional working source next to it: `src/` with the deck and relative assets (`fonts/`, `img/`). Ship one self-contained file by inlining everything:

  ```bash
  python3 <skill>/scripts/inline_assets.py src/deck.html html/202612-topic/202612-topic.html
  ```

  This base64-embeds the Mona Sans woff2, photos and screenshots, so the deck opens by double-click, offline, and survives email or Slack.
- Old or customer-specific decks that are no longer maintained go to `html/archived/`. Move them there; don't delete them (`~/.Trash` isn't readable by tools, so deleted files can't be recovered from here).
- Editing a big inlined deck: don't open base64 blobs in the editor.
  - Make targeted edits with a small Python heredoc that asserts the target string occurs exactly once (`assert h.count(old) == 1`) before replacing it.
  - Or keep a `build.py` that slices `<section>` blocks with `<section(?:[^>"]|"[^"]*")*>.*?</section>` and reassembles them.
  - To read the deck, strip the base64 first, e.g. `re.sub(r'base64,[A-Za-z0-9+/=]+', 'base64,DATA', h)` into `/tmp`.

## Verification (do it, don't assume)

1. **Story flow.** Run `scripts/outline.py` and follow `story-flow.md`. This happens after every change.
2. **JS syntax** after touching the script:

   ```bash
   sed -n '/<script>/,/<\/script>/p' deck.html | sed '1d;$d' > /tmp/d.js && node --check /tmp/d.js
   ```

3. **Look at every slide you touched**, plus its neighbours:

   ```bash
   <skill>/scripts/shot.sh deck.html /tmp/shots 12 13 14
   PRESENTER=1 <skill>/scripts/shot.sh deck.html /tmp/shots 12
   ```

   This uses headless Chrome at 1334×750 with fades and builds disabled. Every run gets new file names, so you never look at a cached image. Then view the PNGs and check for:
   - overflow past the bottom padding;
   - text colliding with the footer or crumbs;
   - wrapped titles;
   - empty, unbalanced space;
   - tiny unreadable text. Body text below 18px won't read in a big room.
4. **Show the user**: open the deck in the browser canvas with `#N` on the slide you changed.

## Screenshots of GitHub products

- Prefer the user's real screenshots. If they say a screenshot doesn't show enough of the product, get a wider one rather than cropping tighter.
- Changelog posts often embed MP4s. There's no ffmpeg or PIL on the managed Mac. Extract a frame with a short Swift script that uses `AVAssetImageGenerator` (`copyCGImage(at:)`, then write a PNG through `CGImageDestination`), then crop and resize with `sips` (`sips -c H W --cropOffset Y X`, `sips -Z 1600`).
- Keep the image under about 400KB before inlining, and put it in a `.shot` frame.

## Environment gotchas

- npm and PyPI are blocked on the managed Mac. Use `gh cfs -- <install>` if you need packages. The scripts here are stdlib Python plus bash on purpose.
- `.foot` was used both for content and for the injected footer. The template scopes the injected one as `.slide>div.foot`, and content takeaways use `.foot-line`. Keep them apart.
- `.rv` and `data-step` don't mix (see `style.md`).
- Headless screenshots look dim if the frame fade hasn't finished. `shot.sh` disables it; do the same in any custom capture.
