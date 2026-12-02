---
name: fmadotto-github-html-deck
description: "Create, edit, restructure and critique Federico's GitHub-branded HTML slide decks: dark GitHub style, Mona Sans, speaker notes, presenter window (P key), single self-contained file. Use this skill whenever the user asks to make slides, build or update a deck or presentation, turn notes or an agenda into slides, add, move, delete, split or reword a slide, fix a slide's layout, add a screenshot or diagram to a deck, critique a deck's story or flow, prepare to present a deck, or refresh a recurring Copilot or GHAS deck. This applies even for a one-line slide edit, because every change must end with the story-flow check this skill defines."
---

# GitHub HTML decks

Federico Madotto (Senior Solutions Engineer, GitHub) presents GitHub Copilot and GHAS to big rooms of customers. His decks are single HTML files in GitHub's dark style, with speaker notes and a presenter window. This skill holds everything learned building them: the engine, the style, his voice, the research rules and, above all, the story discipline. It's self-contained: follow it and the deck should come out the way Federico would build it by hand, whoever is asking.

The single most important idea is this: **a deck is a story, not a stack of slides.** In front of a big crowd, nobody remembers a pretty slide. They remember whether they could follow the argument. That's why every change to a deck, no matter how small, ends with the story-flow check below.

## Voice, research and other skills

- **Voice**: `references/voice.md` is Federico's writing voice for slides and notes. Apply it to every line. If the user has their own voice skill installed, this one still wins inside a deck.
- **Research**: `references/research.md` covers every product claim, stat or feature availability. Slides get shown to customers, so they need customer-safe, sourced facts. If a research skill or Slack is available, use it too, under the same customer-safe rules.
- **`frontend-design`, `theme-factory`, `canvas-design`, `brand-guidelines`**: these push a new visual identity or another brand. For GitHub decks this skill's style wins: use them only for ideas inside the GitHub palette and type, never to restyle the deck.

## Bundled files

| File | Read it when |
|---|---|
| `assets/deck-template.html` | Starting a new deck. Copy it; it contains the full engine and example slides of each kind. |
| `assets/fonts/MonaSans.woff2`, `assets/federico.jpg` | Copy them next to the deck source; `inline_assets.py` embeds them. |
| `references/voice.md` | Writing any slide copy or notes. |
| `references/research.md` | Adding or checking any product claim, stat, date or customer story. |
| `references/story-flow.md` | **Every time** you change a deck. It has the checklist and the report format. |
| `references/style.md` | Designing or restyling any slide: tokens, layouts, anti-AI-look rules. |
| `references/engine.md` | Touching the JS or chrome, presenting, file layout, screenshots, verification. |
| `scripts/outline.py deck.html` | Dumping the story spine and catching mechanical flow problems. |
| `scripts/shot.sh deck.html outdir N...` | Screenshotting slides (`PRESENTER=1` adds the presenter view). |
| `scripts/inline_assets.py src out` | Building the single self-contained file. |

## Workflow: new deck

1. **Get the inputs.**
   - Audience and size: a big public crowd, or one customer?
   - Length in minutes. Plan about 1 slide per minute, plus backups.
   - Topic, agenda or prep notes.
   - Any must-have product or customer story.
   - Ask only for what you can't infer.
2. **Write the story before any HTML.** Propose this in chat and get a yes before building:
   - **Thesis**: one or two short sentences that the whole talk proves, e.g. "The best engineers lead agents. The best teams build systems." It goes on the cover.
   - **Acts**: 4 to 6, named from the thesis, each with a one-line claim. A typical arc is:
     1. what's possible now;
     2. where it goes wrong;
     3. the thesis, part 1;
     4. the thesis, part 2;
     5. how it runs on GitHub (with proof);
     6. how to start.
   - **Slide list**: one line per slide, the title as a claim.
3. **Build from the template.**
   - Create `html/YYYYMM-topic/` (recurring generic deck) or `html/YYYYMMDD-customer/` (one customer call, exact call date), and copy in `assets/deck-template.html`, the font and the photo.
   - Replace the example slides and set `<title>`, `data-presenter` and `data-rows`.
   - Write the notes as you go.
4. **Inline the assets** if any are relative: run `scripts/inline_assets.py`.
5. **Verify** (see `references/engine.md`):
   - JS syntax check if you touched the script;
   - screenshots of every slide;
   - the story-flow check.
6. **Show** the deck in the browser canvas, then report the flow table.

## Workflow: editing an existing deck

1. Read the spine first: `python3 scripts/outline.py deck.html`. Know where you are in the story before changing anything.
2. Make the change with targeted, asserted replacements. Big decks carry megabytes of base64, so never rewrite the whole file by hand.
3. Fix anything the change broke around it:
   - the previous slide's `→ Next:` bridge and the moved slide's own bridge;
   - the agenda and the act labels;
   - the map and crumb order;
   - references in other notes.
4. Screenshot the changed slide and its neighbours.
5. **Run the story-flow check and end the reply with the flow report.** This isn't optional, even for "just change this word". A renamed act or a moved slide is exactly how a deck quietly stops making sense.

## The story-flow check (every change)

Full checklist and report format: `references/story-flow.md`. The short version:

- `outline.py` reports no issues: every slide has notes ending in `→ Next:`, and no notes mention "slide NN".
- Agenda = dividers = `data-sec` labels: the same acts, in the same order.
- The thesis is the spine; every act serves it.
- Each bridge is paid off by the next slide, and each title is a claim its content delivers.
- Nothing is used before it's introduced: concepts, frameworks, crumbs, products.
- Map order = slide order = crumb order.
- No orphan concepts, no repeated memes, stats or punchlines.
- There's real, customer-shareable proof.
- The ending is actionable (what to do in the first weeks), then the recap, Questions, Resources, and backups after that.

End with the act-level flow table. Flag what you changed to keep the flow intact, and what you're unsure about.

## Content rules (learned the hard way)

**Tone and copy**
- Concise and plain. No jargon, no AI slop ("unlock", "supercharge", "seamless"), no hype.
- Don't make claims you can't back. "It doesn't matter who sends the PR" was too bold; say what's true.
- No em or en dashes anywhere, including notes and titles. Use European dates.
- Titles are claims, in sentence case: "Agents solve tasks. They don't keep codebases healthy." Not "Agent limitations".
- One idea per slide, and one line per item. The detail goes in the notes.

**GitHub product naming**
- Use Title Case for product surfaces: Copilot App, Cloud Agent, Copilot CLI, Code Review, Agent Merge, Copilot Autofix, Secret Protection, Code Security, Copilot Metrics.
- Always include the **Copilot App** when showing where agents run. Don't mention Copilot Spaces.
- Use the framework verbs precisely:
  - **Define** covers instructions, rules, custom agents, MCP and plans.
  - **Deliver** covers agents writing and fixing code, including Autofix and "Fix with Copilot".
  - **Detect** covers finding problems: CodeQL, secret scanning and push protection, Code Review.
  - Fixing a finding is Deliver, not Detect.
- If the map reads Define → Deliver → Detect, the walk-through follows that order.

**Delivery**
- Slides must stand without a demo. Never write "live demo", "demo time" or "see backup slide" on a slide; a demo is a speaker decision, so mention it in the notes.
- Backups live after Resources, labelled `Backup · <act>`, and are never referenced from main slides.
- Memes:
  - must be self-explanatory or have a one-line subline;
  - get no credit captions and no stray meta text;
  - one per act at most.
- Sources: one discreet linked `.src` line, not a paragraph of credits. Cite a source once, on the slide where its claim first appears. Don't repeat the same attribution on every slide that builds on it; the Resources slide covers the rest.

**Cover and chrome**
- The agenda slide is titled "Agenda" and has no `data-sec` label: a section label above the agenda adds nothing.
- Section labels must carry meaning. A `data-sec` label repeats on every slide in the act, so it should name what the act proves (e.g. "You own the plan and the review"), not repeat a slogan from the cover that tells the audience nothing new.
- The eyebrow is the month and year only ("December 2026"). It never repeats the title or carries an old title.
- Name and role go bottom-left with the round photo.
- The footer name is in the same mono font as the section label, at the same size or smaller. Slide numbers are always in the footer.

## Presenter

The template's cover, footer (`data-presenter`) and photo (`assets/federico.jpg`) are Federico's. Keep them for his decks. If a colleague presents, change the name, role, photo and `data-presenter` together, so the cover never shows one person's name with another's face.

## Presenting

The P key opens the presenter window: notes, timer, current and next title. To present without exposing notes:

1. Put the presenter window on the laptop screen.
2. Go fullscreen (F) on the slides window.
3. Share **only that window**.

Details and fallbacks are in `references/engine.md`. If the user asks how to present, tell them this; don't suggest the N notes panel for a live session, since it's part of the shared window.

## Before you reply

- [ ] `outline.py` shows no issues, and you read the spine as an audience member.
- [ ] You looked at screenshots of every slide you touched, plus its neighbours.
- [ ] Notes were updated, and the bridges into and out of the change still work.
- [ ] Voice self-check passed (`references/voice.md`): no em or en dashes, European dates, no hype.
- [ ] Research self-check passed (`references/research.md`): every claim sourced, nothing internal.
- [ ] No "live demo" text, product names in Title Case.
- [ ] The reply ends with the flow table, plus a canvas link to the changed slide.
- [ ] When you say you updated speaker notes, also say where they are: the P presenter window, or `<aside class="notes">` in the slide.
