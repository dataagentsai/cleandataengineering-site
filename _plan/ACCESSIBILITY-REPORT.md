# Accessibility report: cleandataengineering.ai

Date: 2026-12-18. Method: static scan of 1,033 built pages in this repo (the same files GitHub Pages serves), plus a contrast calculation on the theme colours. Measured against WCAG 2.2 level AA. It is not a screen-reader or keyboard walkthrough, so it cannot catch everything.

## Summary

The site's basics are in good shape: every page has a language, a title and (except 10 old pages) a viewport tag, images all have alt text, diagrams carry `role="img"` and `aria-label`, no page blocks zoom, no positive tabindex, no empty buttons. The main text colours pass AA comfortably. The weak spots are structural and repeated across the whole site, so a few template fixes clear most of the findings.

## What passes

| Check | Result |
|---|---|
| `<html lang>` | present on all pages |
| `<title>` | present on all pages |
| Images without `alt` | 0 |
| Inline SVG diagrams without a name | 0 (they use `role="img"` + `aria-label`) |
| Buttons without a name | 0 |
| Zoom blocked by the viewport tag | 0 |
| Positive `tabindex`, `onclick` on non-interactive tags, iframes without title | 0 |
| Text contrast: ink on white 16.5:1, muted on white 7.5:1, accent on white 7.8:1 | pass (AA needs 4.5:1) |

## Findings, most pages first

| # | Finding | Pages | WCAG | Severity | Fix |
|---|---|---|---|---|---|
| 1 | No skip-to-content link | 1,032 | 2.4.1 Bypass Blocks | High. Keyboard users tab through the whole left menu on every page. | Add one `<a class="skip" href="#main">` as the first element, and `id="main"` on `<main>`, in `_site/nav.py` and the shared shell. |
| 2 | Left menu headings are `<h4>`, and they come before the page `<h1>` | 870 | 1.3.1, 2.4.6 | Medium. Screen-reader heading lists start with "Concepts", "On your cloud"... instead of the page title. | Turn the menu group titles into `<p class="navhead">` (or a list with `aria-label`) inside `<nav aria-label="Site">`. |
| 3 | Duplicate `id` values | 217 (413 repeats) | 4.1.1 / ARIA references | Medium. Anchor links and label links can point at the wrong element. e.g. id `fa` repeats on /forward-deployed/. | Make ids unique per page; check generators in `_guides/` for repeated figure/anchor ids. |
| 4 | Heading levels skipped (h2 to h4) | 106 (233 jumps) | 1.3.1 | Low to medium | Follow the order h1, h2, h3. Many come from the menu in #2. |
| 5 | No `<nav>` landmark | 149 | 1.3.1, 2.4.1 | Medium | Wrap the menu in `<nav aria-label="Site">`. |
| 6 | No `<main>` landmark | 34 | 1.3.1, 2.4.1 | Medium | Wrap page content in `<main id="main">`. |
| 7 | Form controls without a label | 20 pages (541 controls) | 1.3.1, 3.3.2, 4.1.2 | High for those pages. The simulators (/learn/agent-harness/series/, /learn/llm-api-sim/) are mostly unusable by screen reader. | Add `<label for>` or `aria-label` to each input, select, textarea. |
| 8 | Data tables with no header cells (`<th>`) | 15 pages (231 tables) | 1.3.1 | Medium | Use `<th scope="col">` for the first row; add a `<caption>` where a table needs a title. |
| 9 | Site search box has `outline:none` and no `:focus` style | search box on every page | 2.4.7 Focus Visible, 1.4.11 | Medium. A keyboard user cannot see the cursor is in the box. | Replace `outline:none` with a visible `:focus-visible` outline (2px accent colour). |
| 10 | Small text: `--faint` grey (#8A8A8A) is 3.45:1 on white and 3.14:1 on the pale blue wash. About 21 uses on the real-time page alone. | most pages | 1.4.3 Contrast | Medium | Darken `--faint` to about #6B6B6B (5.3:1) or use `--muted` (#555, 7.5:1) for text. Keep the pale grey only for decoration. |
| 11 | Font sizes of 10.5–11.5px in tables and captions | about 870 | 1.4.4 (resize), readability | Low to medium | Raise the floor to 13px. |
| 12 | Animations and transitions with no `prefers-reduced-motion` rule | about 895 | 2.3.3 (AAA), good practice | Low | Add `@media (prefers-reduced-motion: reduce){*{animation:none!important;transition:none!important}}` once, in the shared CSS. |
| 13 | Pages with no `<h1>` | 11 | 1.3.1, 2.4.6 | Medium | Mostly old redirect-style pages (/business/, /sponsor/, some /how-we-work/data-essentials/ pages). Add an `<h1>`. |
| 14 | No viewport meta (mobile layout breaks) | 10 | 1.4.10 Reflow | Medium | Same old pages as #13; add `<meta name="viewport" content="width=device-width,initial-scale=1">`. |
| 15 | Link text "here" or "read more" | 4 | 2.4.4 | Low | /certifications/.../Foundations-Mock-Exam-6 and 7 `plain/` pages. Say where the link goes. |
| 16 | Two `<h1>` on one page | 1 | 1.3.1 | Low | /learn/agent-harness/series/ |
| 17 | Pale rule/border colour #CFCAC0 is 1.6:1 against white | where borders define a control | 1.4.11 Non-text Contrast | Low. Fine for decoration; fails if it is the only edge of an input or button. | Use `--ink` (already used on the search box) for control borders. |

## Fix order (impact first)

1. **Shared shell, one edit, fixes most pages:** skip link, `<nav>` and `<main>` landmarks, menu headings that are not `<h4>`, visible focus style, `--faint` colour, reduced-motion rule. That clears #1, 2, 4 (mostly), 5, 6, 9, 10, 12 across about 1,000 pages after a rebuild.
2. **Simulators and tables:** labels on the 20 form pages, `<th>` on the 15 table pages (#7, #8).
3. **Generators:** unique ids (#3), minimum font size (#11).
4. **Ten legacy pages:** h1, viewport, `<main>` (#13, #14, #6).

## Not covered (needs a browser or a person)

- Real keyboard tab order and focus traps on the simulators and the home picker.
- Screen-reader reading order (NVDA / VoiceOver) and whether diagram `aria-label` text actually conveys the diagram.
- Contrast of text drawn inside SVG diagrams and on the pastel fills.
- Zoom to 200% / 400% reflow, and touch-target size (2.5.8).
- Video or audio captions (none found in the scan).

Next step if you want it: run axe-core in headless Chrome on about 15 key pages for confirmation before and after the shell fix.
