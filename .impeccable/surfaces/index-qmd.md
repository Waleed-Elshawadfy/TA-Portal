---
version: 1
slug: "index-qmd"
primary_target: "index.qmd"
related_targets: ["2026-2027/index.qmd","2026-2027/fall/index.qmd","2026-2027/fall/test_course/index.qmd","archive/index.qmd"]
---

# Home / TA Portal

## Scope

Redesign the portal shell and its main entry surface: home, year, semester, archive, and course landing pages share one visual world. Course content pages inherit it. No new courses or claims.

## Mode

Operate. Students scan for their year, semester, and course, then open material. Clarity, speed, and the current term lead.

## Audience and Job

Zagazig University engineering students on a phone between classes. They need the current tutorial or assignment in a few seconds, and last year's material when revising.

## Proof

The existing year-indexed course folders, tutorial listing, assignment table, contact details, and archive. The only live catalogue entry is the test course; it stays labelled as such.

## Constraints

Quarto static site, Bootstrap shell, no accounts or backend, no invented courses or dates. Preserve the existing information architecture and all working links. Keep dark mode and reduced motion.

## Direction contract

**THESIS:** The portal is a course packet, not a dashboard: a printed, tabbed teaching handout whose first page is the current term and whose course pages read like the sheets inside. It refuses the generic card grid and hero-metric portal.

**OWN-WORLD:** Pale blue paper `#EAF1F7`, navy ink `#101D2A`, light-blue cover `#9EC9E4`, deep petrol blue `#17556E`, signal blue `#1D5578`. Alexandria for display and interface, Literata for reading, Azeret Mono for labels and figures. Physical details: page numbers, hairline rules, cover tabs, an imprint block, and a cancelled stamp for archived packets. The semester tab is the signature move: a strip of coloured tabs on the packet edge, current tab decoded, archive tab stamped.

**STORY:** A student sees the current term and opens the current course in one action. They can step to the other semester, the archive, or contact without learning a new model. A returning student sees the year as a sequence, not a feed.

**FIRST VIEWPORT:** At 1440 × 900: 64px paper nav; below it a two-column sheet. Left 7/12 is a light-blue cover with the name at display scale, role, current packet label, and the primary action. Right 5/12 is the contents page: page-numbered index and the live current-course entry. A vertical thumb-tab strip sits on the right edge; Fall is current, Spring and Archive are quieter. On mobile the cover stacks above the contents and the tabs become a horizontal row.

**FORM:** Candidate 5 of 7 grounded directions. `seed: 02fff03acceac222`.

**FINISH:** "unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance"

## Raises from declined challengers

- **Saville catalog — colour as code:** semester tabs carry flat colour roles, and the active tab alone is decoded in text.
- **Doujin catalog — index as map:** contents rows carry page numbers and a visible route through the packet, rather than a generic card grid.
- **Labanotation — time as an axis:** year and semester order reads in one direction, with the current term marked.
- **Jet-age ticket — cancel, don't delete:** archived packets keep their place and receive a visible archive stamp instead of disappearing.
- **Ikeda datamatics — one precise line:** a single ruled signal mark in the current-course entry, not scattered plots across the page.

## Open Decisions

- Whether to replace the generic profile illustration with authored material.
- Real course list and dates must come from the site owner.
