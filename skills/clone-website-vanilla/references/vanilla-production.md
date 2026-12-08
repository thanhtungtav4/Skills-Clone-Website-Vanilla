# HTML5 / FLOCSS / Vanilla JS standards

Use this reference only to implement or review the new site. The main skill controls asset permissions, preview indexing, and publication.

## Coding standard (コーディング規約)

### HTML5 (mandatory)

The output is HTML5 per the WHATWG HTML Living Standard and must pass the W3C Nu HTML Checker with zero errors.

**Document skeleton**
```html
<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>…</title>
  <meta name="description" content="…">
  <!-- Canonical for the approved live URL, not the reference site. -->
  <meta name="format-detection" content="telephone=no">   <!-- JP sites -->
  <link rel="preconnect" href="…" crossorigin>
  <link rel="preload" as="image" href="…" fetchpriority="high">  <!-- only if LCP is not an <img> in the first HTML -->
  <link rel="preload" as="font" type="font/woff2" href="…" crossorigin>
  <style>/* critical CSS */</style>
  <meta property="og:…" content="…"> <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="favicon.ico" sizes="32x32"> <link rel="icon" href="icon.svg" type="image/svg+xml"> <link rel="apple-touch-icon" href="apple-touch-icon.png">
  <script type="module" src="js/main.js"></script>
</head>
<body>
  <a class="u-skip-link" href="#main">本文へスキップ</a>
  <header class="l-header">…<nav aria-label="グローバルナビゲーション">…</nav></header>
  <main id="main" class="l-main">…sections…</main>
  <footer class="l-footer">…</footer>
  <link rel="stylesheet" href="css/style.[hash].css">
</body>
</html>
```
(`lang`, skip-link text and `aria-label` follow the site's language; `<html lang>` matches the original.)

**Sectioning and semantics**
- Landmarks: exactly one `<header>` (site), `<main>`, `<footer>` (site); `<nav>` for navigation groups (label each when more than one); `<aside>` for tangential content.
- `<section>` only when the block has a heading; otherwise `<div>`. `<article>` for self-contained items (news posts, cards that stand alone). One `<h1>`; heading levels never skip.
- Use the right element: `<figure>`/`<figcaption>` for captioned media; `<time datetime="2026-09-28">` for dates (お知らせ); `<address>` for contact info; `<dl>` for spec tables/Q&A pairs; `<table>` with `<caption>`, `<th scope>` for real tabular data; `<ul>`/`<ol>` for lists including nav and card grids; `<blockquote cite>` for quotes; `<small>` for fine print/copyright; `<mark>`, `<strong>`, `<em>` for meaning, not styling.
- `<button type="button">` for actions, `<a href>` for navigation. Never a clickable `<div>`/`<span>`.
- ARIA only where native HTML5 can't express it (first rule of ARIA). Don't add `role` that duplicates native semantics.

**Native HTML5 features before JavaScript**
| Need | HTML5 solution |
|---|---|
| Modal, SP hamburger menu | `<dialog>` + `showModal()` (focus trap, Esc, `::backdrop` built in) |
| Dropdown, tooltip menu | `popover` attribute + `popovertarget` (light-dismiss built in) |
| Accordion / FAQ (one open at a time) | `<details name="faq"><summary>` |
| Carousel / slider | scrollable list + CSS `scroll-snap`; buttons only scroll it |
| Responsive / art-directed images | `<picture>` + `<source type media srcset>` + `<img sizes>` |
| Lazy media | `loading="lazy"` on `<img>`/`<iframe>`; `preload="none"` on `<video>` |
| Priority | `fetchpriority="high"` on the LCP `<img>` |
| Page-internal links | `<a href="#id">` + CSS `scroll-behavior` + `scroll-margin-top` |
| Background video | `<video autoplay muted loop playsinline poster>` |
| Repeated markup cloned by JS | `<template>` |
| Form validation (contact お問い合わせ) | `type="email"/"tel"/"url"`, `required`, `pattern`, `inputmode`, `autocomplete`, `<label for>`, `<fieldset>`/`<legend>`, `:user-invalid` styling |
| Progress / meters | `<progress>`, `<meter>` |

**Forbidden (obsolete or non-conforming)**: `<font>`, `<center>`, `<marquee>`, `<big>`, `<tt>`, `<frame>`, presentational attributes (`align`, `bgcolor`, `border` on img, `width` on table cells), `<a>` without `href` used as a button, `<br>` for spacing, inline `style=` and inline event handlers (`onclick`), duplicate IDs, block elements inside `<p>`, interactive elements nested in `<a>`/`<button>`, `type="text/javascript"` (unnecessary), self-invented tags.

**Media attributes on every `<img>`**: `alt` (decorative → `alt=""`), `width` and `height` (intrinsic, prevents CLS), `decoding="async"`, `loading="lazy"` below the fold; the LCP image: `fetchpriority="high"`, never lazy.

**Formatting**: 2-space indent, lowercase tags/attributes, double-quoted attribute values, `<!doctype html>` lowercase, void elements without a trailing slash (`<img …>`, `<br>`), one attribute order: `class id data-* src/href for type name value alt title role aria-*`.

**Responsive line breaks** as JP sites do: `<br class="u-sp-only">` / `<br class="u-pc-only">` only where the original breaks lines intentionally.

### CSS — FLOCSS + cascade layers
- Naming: `l-` layout, `c-` component, `p-` project, `u-` utility, `is-` state (`is-active`, `is-open`, `is-scrolled`), `js-` JS hooks (never styled). Elements/modifiers in BEM: `p-hero__title`, `c-button--primary`.
- Layer order declared once: `@layer reset, tokens, base, layout, component, project, utility;`. Utilities win without `!important`.
- A `p-` file only selects inside its own root. No ID selectors, no `!important`, flat specificity (`:where()` in reset/base).
- **Tokens** in `_tokens.css`: colors, font stacks, font sizes, spacing, radii, shadows, easings, z-index scale (`--z-header`, `--z-modal`), header height.
- **Units:** layout in px/%/vw as extracted; font sizes in `rem` (keep the 16px root — no `62.5%` trick); unitless `line-height`; `letter-spacing` in `em`. `clamp()` only where the original scales fluidly; verify at 1440 / 1024 / 768 / 375.
- **Breakpoints:** the ones observed on the original. If the original scales with the viewport (common in JP: design width 375 SP / 1440 PC), reproduce with `clamp()`/`vw` against that width.
- Range syntax `@media (width >= 768px)`; hover styles inside `@media (hover: hover)`; `@media (prefers-reduced-motion: reduce)` disables non-essential motion.
- Animate only `transform` and `opacity` (and `filter` sparingly). `will-change` only during animation.
- Below-the-fold sections: `content-visibility: auto; contain-intrinsic-size: auto <measured-height>px;`.
- `scroll-margin-top: var(--header-height)` on anchor targets.
- Style native HTML5 widgets instead of rebuilding them: `dialog::backdrop`, `details[open]`, `summary::marker`/`::-webkit-details-marker`, `[popover]:popover-open`, `@starting-style` for enter animations, `interpolate-size: allow-keywords` for smooth `<details>` height (wrapped in `@supports`).

### Japanese typography (mandatory for `lang="ja"`)
- Font stack: web font first, then `"Hiragino Sans", "Hiragino Kaku Gothic ProN", "Noto Sans JP", "Yu Gothic", YuGothic, Meiryo, sans-serif` (mincho: `"Hiragino Mincho ProN", "Yu Mincho", YuMincho, "Noto Serif JP", serif`). Follow the reference’s typography only with fonts you are allowed to use; otherwise choose a licensed equivalent.
- Never ship a full CJK font. Use Google Fonts (auto unicode-range chunks) with `display=swap`, or self-host a woff2 subset made with `pyftsubset` containing the page's characters (plus JIS level-1 kanji if text is dynamic), keeping layout features (`palt`).
- Reproduce `font-feature-settings: "palt"`, `letter-spacing` and `line-height` exactly — they define JP design. Body usually `line-height` 1.7–2.0.
- Line breaking: body `line-break: strict; overflow-wrap: anywhere; text-wrap: pretty;`; headings/short copy `word-break: auto-phrase; text-wrap: balance;` with `<wbr>` or manual breaks where the original controls them.
- `text-spacing-trim` to match the original's bracket spacing (「」（）).
- Keep full-width/half-width characters exactly as the source; never convert.
- Native `<ruby><rt>` and `writing-mode: vertical-rl` when the original uses them.

### JavaScript
- No JS needed for first paint; content and links work if JS fails.
- `<script type="module">` in `<head>` (deferred by nature). `main.js` finds `[data-module]` roots and `import()`s only modules present; below-fold modules init when their root nears the viewport (IntersectionObserver) or on first interaction.
- Each module exports `init(root)`, uses `js-` classes or `data-` hooks, toggles `is-`/`aria-*`/`data-state`; all visual change lives in CSS. JS mostly wires native HTML5 features (`dialog.showModal()`, `popover`, `details`), it doesn't replace them.
- Scroll-linked effects: CSS scroll-driven animations (`animation-timeline: view()`/`scroll()`) inside `@supports`; fallback = IntersectionObserver or one passive scroll listener + `requestAnimationFrame`. Never read layout and write styles in the same frame.
- INP: minimal work in handlers; yield (`await scheduler.yield?.()` → fallback `setTimeout(0)`) before non-urgent work.
- Accessibility: `aria-expanded`/`aria-controls` kept in sync, focus returns to the trigger, `:focus-visible` ring shown.
- Third-party libraries only when native HTML5/CSS/JS can't match a defining effect (e.g. complex GSAP timelines): lazy-loaded, version-pinned, self-hosted in `dist/`, justified in `PAGE_TOPOLOGY.md`. Smooth-scroll libraries become native `scroll-behavior: smooth` unless inertial scrolling is a defining feature; if kept, lazy-load and disable under reduced motion.

### Media
- `scripts/optimize-images.mjs` (sharp via npx): AVIF + WebP at 1×/2× of the largest rendered width (measured at 1440 and 375), ~60 AVIF / ~75 WebP quality, metadata stripped. SVG stays SVG, optimized with SVGO. Icons used repeatedly → one inline `<svg>` sprite of `<symbol>`s referenced with `<use href="#icon-…">`.
- Videos: original kept (re-encode to MP4 H.264 + WebM if > 5 MB and ffmpeg exists), `preload="none"`/`"metadata"`, always a `poster`, background videos `autoplay muted loop playsinline`, paused off-screen and under reduced motion. YouTube embeds → lite facade (thumbnail + `<button>`, iframe injected on click).
- Fonts: preload at most 2 above-the-fold faces; `font-display: swap`; a fallback `@font-face` with `size-adjust`/`ascent-override`/`descent-override` matched to the web font to remove font-swap CLS.

## Build (small, required for delivery)

Authoring stays readable plain files in `src/` (it also works unbuilt on a static server for debugging). `scripts/build.mjs` (Node 18+, tools only via `npx`) produces `dist/`:
1. Stitch `partials/*.html` into `index.html` in `PAGE_TOPOLOGY.md` order.
2. Concatenate CSS in layer order into one file and minify with Lightning CSS (browserslist `>0.5% in JP, last 2 versions, not dead` for JP sites, `defaults` otherwise).
3. Inline critical CSS (foundation + layout + above-the-fold `p-`/`c-` files, ≤ 14 KB) in a `<style>` in `<head>`; link the full stylesheet at the end of `<body>` so it never blocks first render.
4. Minify JS modules with esbuild (keep lazily-imported modules as separate files).
5. Copy optimized assets with content-hashed filenames and update references.
6. Minify HTML (collapse whitespace, keep `<pre>`/`<textarea>`), then run the HTML5 validator on the result.
