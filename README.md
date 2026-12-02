# fmadotto-github-html-deck

A Copilot skill for building GitHub-branded HTML slide decks the way Federico Madotto builds them by hand: a single self-contained HTML file in GitHub's dark style, with speaker notes, a presenter window, his writing voice, customer-safe research rules and a story-flow check after every change.

## Install

Copilot CLI:

```sh
copilot plugin install fmadotto/fmadotto-github-html-deck
```

GitHub Copilot app: **Customize → Plugins**, add `fmadotto/fmadotto-github-html-deck`, then restart the app.

## Use

Ask for what you need in plain words, for example:

- "Build a 30 minute Copilot deck for a room of 200 developers from these notes."
- "Move the metrics slide into part 5 and check the flow."
- "Critique this deck's story."

The skill writes the story (thesis, acts, slide titles) for you to approve before it builds anything, and every edit ends with a flow report.

## Presenting

Open the deck in Chrome. Press **P** for the presenter window (notes, timer, next slide), **F** for fullscreen. Keep the presenter window on your laptop screen and share only the slides window.

## Requirements

- Python 3 for `outline.py` and `inline_assets.py`.
- Google Chrome for `shot.sh` screenshots. Set `CHROME=/path/to/chrome` if it isn't in `/Applications`.

## Presenter

The template ships with Federico's name and photo. If you present, swap the name, role, photo and `data-presenter` together; the skill knows how.

## What's inside

```
skills/fmadotto-github-html-deck/
├── SKILL.md                 workflow, content rules, story-flow check
├── references/              voice, research, story flow, style, engine
├── assets/                  deck template, Mona Sans, presenter photo
└── scripts/                 outline.py, shot.sh, inline_assets.py
```
