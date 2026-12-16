---
name: TA Portal
description: A course packet for Zagazig University ECE students — the current term first, past years kept exactly as taught.
colors:
  paper: "#eaf1f7"
  paper-2: "#dfe9f2"
  paper-3: "#d2dfea"
  ink: "#101d2a"
  ink-2: "#2b3d4d"
  muted: "#566b7c"
  rule: "#c5d4e1"
  rule-2: "#a5b9cb"
  cover: "#9ec9e4"
  cover-deep: "#2b6f8e"
  cover-ink: "#0e1e2b"
  accent: "#17556e"
  signal: "#1d5578"
  archive: "#546575"
typography:
  display:
    fontFamily: "Alexandria, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(3.4rem, 6.2vw, 5.6rem)"
    fontWeight: 700
    lineHeight: 0.92
    letterSpacing: "-0.04em"
  section:
    fontFamily: "Alexandria, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(2rem, 3.2vw, 3rem)"
    fontWeight: 650
    lineHeight: 1.04
    letterSpacing: "-0.035em"
  title:
    fontFamily: "Alexandria, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.45rem"
    fontWeight: 650
    lineHeight: 1.18
    letterSpacing: "-0.035em"
  lead:
    fontFamily: "Literata, Georgia, Times New Roman, serif"
    fontSize: "1.25rem"
    fontWeight: 400
    lineHeight: 1.6
  body:
    fontFamily: "Literata, Georgia, Times New Roman, serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.68
  label:
    fontFamily: "Azeret Mono, ui-monospace, SFMono-Regular, Menlo, monospace"
    fontSize: "0.72rem"
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: "0.08em"
rounded:
  paper: "2px"
  control: "2px"
spacing:
  xs: "8px"
  sm: "12px"
  md: "16px"
  lg: "24px"
  xl: "40px"
  2xl: "64px"
  3xl: "96px"
components:
  button:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "10px 16px"
    height: "44px"
  button-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
  button-cover:
    backgroundColor: "{colors.cover-ink}"
    textColor: "{colors.cover}"
    rounded: "{rounded.control}"
    padding: "10px 16px"
    height: "44px"
  button-cover-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.cover-ink}"
    rounded: "{rounded.control}"
    padding: "10px 16px"
    height: "44px"
  packet-tab:
    backgroundColor: "{colors.paper-2}"
    textColor: "{colors.ink-2}"
    rounded: "0"
    width: "34px"
  packet-tab-current:
    backgroundColor: "{colors.cover}"
    textColor: "{colors.cover-ink}"
    rounded: "0"
    width: "34px"
  access-card:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.paper}"
    padding: "36px"
  access-card-current:
    backgroundColor: "{colors.cover}"
    textColor: "{colors.cover-ink}"
    rounded: "{rounded.paper}"
    padding: "36px"
---

# Design System: TA Portal

## Overview

**Creative North Star: "The Course Packet"**

The portal is a printed, tabbed teaching handout, not a dashboard. The home page is the packet cover: an institutional imprint, the teacher's name at poster scale, the current packet label, and one action to open the term. The right-hand page continues as a contents sheet with page-numbered rows and the live course entry, so the first screen answers "what is current, and where do I click".

Every other surface is a sheet inside the same packet. Year pages are divider sheets with two semester cards, semester pages are section openers, course pages are the ruled handouts that carry tutorials and assignments, and the archive keeps old packets in place under a cancelled stamp instead of deleting them. The world refuses the generic portal: no hero metrics, no uniform icon-card grid, no gradients, no rounded product cards.

Key Characteristics:
- Pale blue paper field, navy ink, one light-blue cover, deep petrol-blue links, blue signal marks.
- Hairline rules do the structural work; corners stay at 2px.
- Alexandria display, Literata reading, Azeret Mono for labels, dates, and page numbers.
- Packet-edge tabs: one tab decoded in cover colour, the rest quiet paper.
- Page numbers and index rows that read like a printed contents page.

**Raster provenance.** The design layer ships no raster imagery; logo, favicon, and cover marks are SVG. The only rasters the site serves are pre-existing tutorial figures under `2026-2027/fall/test_course/tutorials/assets/images/` (matplotlib plots generated from the tutorial code plus the OPA134 open-loop-gain scan from the TI datasheet, committed before this redesign). Review captures in `.impeccable/review/final-*` are evidence, not shipping assets.

## Colors

A pale blue paper field with navy ink carries almost everything; light sky blue is reserved for the cover and the current state, deep petrol blue for links, signal blue for small marks.

### Primary
- **Sky Cover** (`cover`): the packet cover, the current semester card, the current tab, and the title-banner rule. It is the only large blue field on a page.
- **Cover Ink** (`cover-ink`): all text and rules on the cover. Solid navy, never a translucent tint.
- **Cover Deep** (`cover-deep`): the darker blue for link hover on paper and scrollbar hover; light blue in dark mode.

### Secondary
- **Deep Petrol Blue** (`accent`): links, focus rings, and the tip callout rule. It reads as ink with a colour, not as a second brand.

### Neutral
- **Paper** (`paper`, `paper-2`, `paper-3`): the pale blue page, inset blocks, and the quiet tab field.
- **Ink** (`ink`, `ink-2`): headings and body text; `ink-2` carries secondary running text and metadata.
- **Muted** (`muted`): labels, breadcrumb current page, and footer text that must still pass AA on paper.
- **Rules** (`rule`, `rule-2`): hairlines and table rules; `rule-2` also outlines quiet chips.

### Signal
- **Signal Blue** (`signal`): the square beside "Now in session" and warning callout rules. Small marks only.
- **Archive Slate** (`archive`): the cancelled-stamp ink for retired packets.

### Named Rules

**The Solid Cover Ink Rule.** Text on the cover is solid `cover-ink`; a translucent tint loses AA and is a defect, even when it looks softer.

**The One Decoded Tab Rule.** Exactly one packet tab carries cover colour. If two tabs shout, the student has no current term.

## Typography

**Display / Body / Label Fonts:** Alexandria for display and interface, Literata for reading, Azeret Mono for labels and figures. All three are self-hosted as woff2; there is no system-display fallback voice.

### Hierarchy
- **Display** (Alexandria, `display`): the cover name only, set tight and allowed to run to two lines.
- **Section** (Alexandria, `section`): page titles and major section headings.
- **Title** (Alexandria, `title`): card and listing titles.
- **Lead** (Literata, `lead`): the one-sentence page intro directly under a title.
- **Body** (Literata, `body`, 65–75ch measure): running copy and course descriptions.
- **Label** (Azeret Mono, `label`, tracked caps): dates, page numbers, status labels, breadcrumbs, metadata keys, and footer lines.

### Named Rules

**The Mono-Is-Measurement Rule.** Monospace marks data and wayfinding (dates, page numbers, status, metadata), never ordinary prose. Using it as a "technical" costume breaks the packet's voice.

## Layout

The site is a sheet centred in a paper field. The home sheet is capped at `--container` (1280px) with a fluid gutter; its hero is a 7:5 split of cover and contents, and the cover keeps a 610px minimum height on desktop. Inner pages use Quarto's page columns: 270px docked sidebar, 860px body, 250px margin.

- **Navigation:** 64px paper navbar with a hairline rule under it; on mobile the header scrolls away with the page and the breadcrumb bar shows only the current page.
- **Breakpoints:** 1180px quiets the packet tabs; 1020px stacks the hero and turns tabs into a horizontal row; 991.98px collapses the sidebar; 720px tightens gutters and cover padding.
- **Spacing rhythm:** label to value is tight (`xs`), blocks separate at `md`–`lg`, page sections at 4–9rem, and headings always carry more space above than below.
- **Page order:** navbar → title banner (blue top rule, hairline bottom) → page columns → previous/next packet navigation → footer.

## Elevation & Depth

The page is flat paper. Depth appears only as the physical sheet: the hero carries a soft, offset shadow so it sits above the field. There are no inner glows, bevels, or embossed materials.

**Shadow Vocabulary**
- `--shadow-sheet` (`0 28px 70px -44px` ink at 50%): the home packet sheet.
- `--shadow-lift` (`0 14px 30px -24px` ink at 60%): hover lift on listing cards.

Focus is an outline, not a shadow: a 2px `focus` ring with offset.

## Shapes

Corners are 2px or square; nothing is pill-shaped. Separation comes from 1px rules (`rule`, `rule-2`) and from full borders, never a stripe down one side. The cover carries an inset hairline frame 14px from its edge, echoing a printed border. Packet tabs are narrow rectangles on the sheet edge; the archive stamp is a rotated outlined label, reserved for retired packets.

## Components

**Buttons.** Quiet by default: transparent, ink border, 44px tall, display face at 0.8rem. Hover inverts to ink on paper. On the cover, the primary action is solid cover-ink on light blue and the secondary is a ghost with a 78% cover-ink border; both hold AA text contrast.

**Packet tabs.** A vertical strip on the sheet edge, 34px wide and 88px tall, mono caps. Quiet tabs sit on paper-2 with ink-2 text; the current tab is solid light blue with cover ink. Below 1020px they become a horizontal row under the content; the current tab stays decoded.

**Cover.** Imprint line, display name, role, a ruled current-packet block, actions, and a closing line. The imprint is a masthead (university and department), not a decorative eyebrow, and stays above the name.

**Contents index.** Numbered rows (01–04) with hairline separators on the right page, each row a link; the current course sits below a ruled "Now in session" label with term on the right.

**Access cards.** Two-up semester cards at 290px minimum height, paper with a full hairline border. The current card inverts to light blue with cover ink and a signal-blue square status mark; the upcoming card stays paper with a blue status label.

**Listings.** Course and tutorial entries are ruled rows, not floating cards: display title, mono subtitle, Literata description, and an outlined category chip. Dates and points sit in mono.

**Meta strip.** A ruled two-line table (ink top rule, quiet bottom rule) with mono keys and body values; the course level, sections, and office hours live here.

**Archive empty state.** A ruled block with a mono status label and one sentence of plain explanation; it never pretends a packet exists.

**Footer.** Paper-2 field, ink hairline on top, mono 0.72rem in ink-2, three-part alignment.

## Do's and Don'ts

### Do:
- **Do** keep text on the cover at solid `cover-ink`; the measured pass is 9.6:1.
- **Do** use one decoded packet tab and let the others recede.
- **Do** set labels, dates, and page numbers in Azeret Mono at 0.72rem or larger.
- **Do** use full hairline borders and 2px corners for every sheet, card, and chip.
- **Do** keep the institutional imprint and the current-packet label; they are the letterhead.
- **Do** honour `prefers-reduced-motion` and keep focus rings visible in both themes.
- **Do** keep the site light blue in dark mode too: navy field, light-blue cover, dark ink on the cover.

### Don't:
- **Don't** tint cover text with translucent ink or white; it fails AA.
- **Don't** ship Bootstrap's `#6c757d` chrome on paper; use muted or ink-2.
- **Don't** add a coloured stripe to one side of a rounded card.
- **Don't** build a uniform icon + heading + text card grid as page structure.
- **Don't** use gradients, glow, glass, or faked paper texture.
- **Don't** invent courses, dates, or enrolment numbers to fill a layout.
