# Story-flow check

A big room forgives an ugly slide. It doesn't forgive getting lost. Run this check after **every** change to a deck: creating it, adding, moving, deleting, splitting or rewording a slide, even a one-word title edit. A small local edit is exactly how the flow breaks without anyone noticing. Common examples: a renamed act that no longer matches the agenda, a "→ Next:" pointing at a slide that moved, a concept now used two slides before it's introduced.

## Step 1: dump the spine

```bash
python3 <skill>/scripts/outline.py path/to/deck.html
```

This prints one line per slide (`NN [section] {crumb} Title`) and the slide's `→ Next:` bridge. Below that it shows the agenda next to the act labels and lists mechanical issues:

- missing notes;
- missing bridges;
- `slide NN` references in notes, which go stale the moment a slide moves.

Fix every mechanical issue. Then read the spine top to bottom **as the audience would**, titles only, and judge the points below.

## Step 2: judge the flow

1. **Thesis is the spine.** The cover states one thesis, ideally two short lines. Act names come out of it: "The best engineers lead agents. The best teams build systems." gave the acts "Lead the agents" and "Build systems". Every act should visibly serve the thesis. If an act doesn't, cut it or change the thesis.
2. **Agenda = act labels = dividers.** Each agenda item, its divider slide and its slides' `data-sec` labels name the same act, in the same order. The agenda can use a longer wording, but the audience must recognise it as the same act. Each label should state what the act proves; a slogan repeated on every slide is noise. The agenda slide itself carries no label.
3. **Every slide earns the next one.** Each `→ Next:` line in the notes is a spoken bridge, and the next slide must actually pay it off. Read pairs: slide N's bridge, then slide N+1's title. If the bridge is "what the data says" and the next slide is a meme, something is wrong.
4. **Titles are claims, and they match their content.** A title like "Three ways it goes wrong" needs exactly three things under it. A title over four points needs a label that ties each point back to it.
5. **Introduce before you use.** No concept, framework, acronym or product appears before the slide that introduces it. This includes crumbs: don't show Define/Deliver/Detect pills before the map slide that defines them.
6. **Maps and crumbs match the order.** If a framework slide lists Define, Deliver, Detect, the slides that walk through it go in that order, and their `data-row` crumbs light up accordingly. Reorder the slides or the map, never leave them in conflict.
7. **No orphans.** Every concept that's introduced comes back, or it's cut. Director/Performer/Assessor introduced once and never used again was noise.
8. **No repeats.** The same meme, quote, stat or punchline doesn't show up twice. Two slides saying the same thing get merged.
9. **Proof exists.** After the argument comes evidence: one customer story or one real data point with a source. It must be customer-shareable; see `references/research.md` for where to find it.
10. **Pacing.** One idea per slide. Alternate heavy slides (diagrams, data) with light ones (a big statement, a quote, a meme). Three dense slides in a row will lose a big crowd.
11. **The ending is actionable.** Close on what to do next, for example "your first 4 weeks", then a recap of the thesis, Questions and Resources. Not a cheesy callback, not a new idea.
12. **Bridges between acts.** Each divider says in one line why this act follows the last one. Without that, acts feel like separate talks glued together.
13. **Backups stay out of the story.** Backup and appendix slides go after Resources, carry a `Backup · <act>` label, and are never referenced on main slides.

## Step 3: report it

Always end your reply with a short flow report, even for a one-slide edit:

```
Flow check (outline.py: 0 issues)
| Slides | Act                | Beat                                        | OK? |
|--------|--------------------|---------------------------------------------|-----|
| 1-2    | Cover, agenda      | Thesis, then the plan                       | ✅  |
| 3-7    | 1 What's possible  | Speed went up → what teams hand over        | ✅  |
| 8-12   | 2 Where it goes wrong | Data: more output, less quality          | ⚠️ slide 11 repeats slide 9's stat |
...
```

Keep the table at act level, about 6 to 10 rows. Call out anything you changed to keep the flow intact, e.g. "moved the ASOS slide after the map so the proof follows the claim". Flag anything you're unsure about rather than silently "fixing" the author's story.

## When the user asks for a full story critique

Go deeper than the checklist:

- Can you say the talk in three sentences?
- Where would a tired audience member check their phone?
- Which slide would they repeat to a colleague?

Give a numbered list of concrete changes: slide, problem, fix. Order them by impact on the room, not by slide order.
