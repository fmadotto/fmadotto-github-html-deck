# Research: facts that can go on a customer slide

Every product claim, stat, date, feature name or availability statement on a slide will be shown to customers. It needs to be true today and backed by a public source. These rules are bundled here so the skill works on its own.

## Where to look, in order

1. **GitHub Docs** (`docs.github.com`). The authority on product behaviour, configuration and limits.
2. **GitHub Changelog** (`github.blog/changelog`). Best for what shipped, when, and whether it's GA or public preview. Prefer it over the blog for dates.
3. **GitHub Blog** (`github.blog`). Context, announcements, customer stories.
4. **Public roadmap** (`github.com/github/roadmap`). The only roadmap source safe to show customers.
5. **Public GitHub-owned repos** (`github.com/github/*`) and the REST and GraphQL reference.
6. **SE Resource Library** (`se-resource-library.octodemo.com`). Customer-shareable, but not official docs: use it as a complement to a docs link, not instead of one.
7. **Seismic** (GitHub internal). The source for customer stories and proof points. Use only material marked customer-shareable.

Third-party sources (analyst reports, research papers, talks) are fine for industry stats and framing. Cite them as third-party, and check that the claim on the slide matches what the source actually says.

## Internal sources

If Slack, internal repos or M365 tools are available, use them to check what's true right now, e.g. whether a feature in preview went GA last week or was renamed. Never put anything from them on a slide or in a source line:

- no Slack links or quotes, no internal names;
- no dates or quarters that aren't already public ("shipping next quarter" is never OK on a slide);
- if GitHub is publicly working on something but has no public date, say "no public date yet" or leave it out.

## How it lands on the slide

- One discreet `.src` line per slide, linked on the relevant phrase: `<a href="...">GitHub Changelog, 17 Nov 2026</a>`.
- Cite a source once, on the slide where its claim first appears. The Resources slide collects the rest.
- Put an "as of" date on the Resources slide ("Product availability as of 25 November 2026") so a reused deck shows its age.
- Name the Copilot surface precisely (Copilot App, Cloud Agent, Copilot CLI, Code Review, IDE). The same feature word means different things across surfaces.
- Say which plan a feature needs when it matters (Business, Enterprise, GHAS products).
- Mark preview features as preview, on the slide or in the source line.

## When you can't find a source

Say so in your reply, and either cut the claim or soften it to what you can back. Never paraphrase an internal-only fact into a slide line, and never invent a stat or a customer quote.

## Self-check

- [ ] Every product claim has a public source, checked today.
- [ ] Preview vs GA is correct and visible.
- [ ] No internal links, names or non-public dates anywhere in the deck, notes included.
- [ ] Customer stories are customer-shareable.
