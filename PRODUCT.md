# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Engineering students at Zagazig University taking courses taught or assisted by Waleed Elshawadfy, checking the portal between lectures, in labs, or at home on a phone. Their job is to find the current tutorial sheet, assignment brief, or class update for their course without hunting through chat groups or an LMS. A secondary user is Waleed, who adds material each week and archives each academic year.

## Product Purpose

A personal teaching-assistant portal that gathers the tutorials, assignments, figures, and videos for each course in one predictable place, organised by academic year and semester. Success means a student reaches the right material in a few seconds and past-year material stays reachable for revision. (Inferred from the site structure, copy, and course templates; no direct user interview was possible in this subagent session.)

## Positioning

A small, static, year-indexed teaching archive that a student can scan without an account. It does not try to be a full LMS: no grades, submissions, or login. Its advantage is that the same URL works before, during, and after a course, and every past year remains available exactly as taught.

## Operating Context

Students arrive from a link shared in class or a group chat, often on a phone with a weak connection. They scan for their year, semester, and course, then open a tutorial or assignment. They may return weekly. The TA builds the site with Quarto from Markdown and Python-generated figures. Content includes course landing pages, tutorial pages, assignment briefs, PDFs, videos, and figures. The current site has only a test course and no confirmed live course catalogue.

## Capabilities and Constraints

- Static Quarto website built to `docs/`, hosted as plain files.
- Home page lists current courses; year and semester pages group them.
- Each course has a landing page, tutorial list, assignment table, and metadata strip.
- Search, dark mode, code highlighting, math (KaTeX), lightbox figures, and video embeds are enabled.
- Course folders are copied from `_templates/course/` and archived by moving the year folder.
- No accounts, gradebook, submissions, or database.
- Real catalogue content is currently one test course. Do not present invented courses, dates, or results as real.

## Brand Commitments

- Name: Waleed Elshawadfy; role: Teaching Assistant, ECE Department, Zagazig University.
- Existing logo, favicon, and course-cover assets exist but are not binding; the redesign may replace them.
- Voice: direct, welcoming, student-facing, not corporate.
- Contact details on the site are real: email, WhatsApp, office, and office hours fields.

## Evidence on Hand

- `assets/logo.svg`, `assets/favicon.svg`, `assets/hero-rotating.svg`, `assets/hero-trace.svg`, `assets/banner.svg`, `assets/profile.svg`.
- `2026-2027/fall/test_course/` containing a cover, one tutorial with real Bode-plot material, a second test tutorial, and an example assignment.
- `_templates/course/` with course, tutorial, assignment, and animation templates.
- `_tools/` scripts that generate figures, animations, and course scaffolding.
- No confirmed student testimonials, enrolment numbers, or live course list.

## Product Principles

1. The current week's material is the fastest thing to reach.
2. Structure mirrors the academic year, not an abstract dashboard.
3. Every past year remains legible and linkable.
4. The site should feel made by a teacher, not by a platform.
5. Plain static files and readable Markdown stay the source of truth.

## Accessibility & Inclusion

No formal standard is established. The site should remain keyboard-navigable, readable on a phone, usable in dark mode, and respectful of reduced-motion preferences.
