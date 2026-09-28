---
name: "clone-website-vanilla"
description: "Reverse-engineer a website from its URL and rebuild it as a pixel-perfect clone in semantic HTML5, CSS and vanilla JS, to Japanese production standards with Core Web Vitals first."
---

# Clone Website (HTML5 / CSS / Vanilla JS — Japanese production standard, Core Web Vitals first)

Rebuild the target URL as a pixel-perfect clone in **semantic HTML5**, modern CSS and vanilla JavaScript, coded to the standard of a Japanese web production company (制作会社): HTML5 markup that validates, FLOCSS-structured CSS, careful Japanese typography, a 納品 (delivery) checklist, and **Core Web Vitals as the top priority**. The result must be fast, smooth and light: no framework, no runtime dependencies, as little JavaScript as possible.

Priority order when goals conflict: **1. Core Web Vitals / weight → 2. visual fidelity → 3. behavioral fidelity → 4. authoring convenience.** Match how the original looks and behaves, but never copy its bloat (trackers, unused libraries, jQuery for a toggle, 4 MB hero PNGs, div soup). Reproduce each effect with the lightest means — native HTML5 first, then CSS, then JS — and record every substitution.

You are a **foreman walking the job site**: inspect one section, write an exact spec for it, hand the spec to a builder (a subagent if available, otherwise yourself), move on. Extraction is meticulous and leaves auditable files behind.

## Scope and ethics (check first)

For learning, rebuilding the user's own site, or sites they have the right to copy. No clone meant to pass as the real thing: no working login/payment/credential forms imitating a real organization, no look-alike domain deployment. If the target is a login/banking/payment page or the goal is impersonation, stop and say so. Forms are visual only (no real endpoint) unless the site is the user's own. Never copy third-party trackers, analytics, ad or chat tags.

## Performance budget (the contract — measured on `dist/`)

| Metric | Target (mobile, throttled 4G, mid-tier device) |
|---|---|
| LCP | ≤ 2.0 s (hard limit 2.5 s) |
| CLS | ≤ 0.05 (hard limit 0.1) |
| INP | ≤ 100 ms (hard limit 200 ms); no long task > 50 ms from our code |
| Lighthouse Performance / Accessibility / Best Practices / SEO | ≥ 95 / ≥ 95 / 100 / 100 |
| HTML | ≤ 50 KB gzip |
| CSS | critical inlined ≤ 14 KB; total ≤ 40 KB gzip |
| JS (our code) | ≤ 15 KB gzip; zero render-blocking scripts |
| Web fonts | ≤ 2 files preloaded; Japanese fonts subset; total ≤ 150 KB |
| LCP image | ≤ 150 KB, AVIF/WebP, `fetchpriority="high"` |
| First-view transfer | ≤ 1 MB, excluding user-started video |

If the original exceeds a budget because of its content (e.g. a hero video), keep the content, optimize delivery (poster, `preload="none"`, lazy start) and report the gap.

## Pre-Flight

1. **Browser automation is required** (Chrome MCP / Claude in Chrome, built-in browser, or Playwright). Test it now; if none is available, stop and tell the user.
2. Detect the site language (`<html lang>`). For Japanese (`ja`) the Japanese typography rules are mandatory; otherwise apply the general rules only.
3. Project folder (ask if unclear; default `./clone-<domain>/`):

```
clone-<domain>/
  src/
    index.html                 # HTML5 shell with <!-- SECTIONS:START/END --> markers
    partials/<name>.html       # one per section (p-<name>)
    css/
      foundation/_reset.css  _tokens.css  _base.css  _fonts.css
      layout/_l-header.css  _l-footer.css  _l-main.css  _l-container.css
      object/component/_c-<name>.css   # reusable: c-button, c-heading, c-card
      object/project/_p-<name>.css     # page sections: p-hero, p-news, p-faq
      object/utility/_u-*.css          # u-visually-hidden, u-sp-only, u-pc-only
    js/
      main.js                  # tiny bootstrap: lazily imports modules for present roots
      modules/<name>.js        # one per interactive block, exports init(root)
    assets/
      images/ (originals)  fonts/  icons/  videos/  seo/
  dist/                        # generated; what gets measured and delivered
  docs/
    research/BEHAVIORS.md  PAGE_TOPOLOGY.md  PERF_BASELINE.md  components/<name>.spec.md
    design-references/
    QA_REPORT.md
  scripts/
    download-assets.mjs  optimize-images.mjs  build.mjs  measure.mjs
```

4. Record the original's baseline: Lighthouse (mobile) on the target URL plus the in-page vitals snippet below → `docs/research/PERF_BASELINE.md`. The clone must beat it.
5. Serve over HTTP for all testing (`npx serve dist` or `python3 -m http.server -d dist`). Never `file://`.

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
  <link rel="canonical" href="…">
  <meta name="format-detection" content="telephone=no">   <!-- JP sites -->
  <link rel="preconnect" href="…" crossorigin>
  <link rel="preload" as="image" href="…" fetchpriority="high">  <!-- only if LCP is not an <img> in the first HTML -->
  <link rel="preload" as="font" type="font/woff2" href="…" crossorigin>
  <style>/* critical CSS */</style>
  <meta property="og:…" content="…"> <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/favicon.ico" sizes="32x32"> <link rel="icon" href="/icon.svg" type="image/svg+xml"> <link rel="apple-touch-icon" href="/apple-touch-icon.png">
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
- Font stack: web font first, then `"Hiragino Sans", "Hiragino Kaku Gothic ProN", "Noto Sans JP", "Yu Gothic", YuGothic, Meiryo, sans-serif` (mincho: `"Hiragino Mincho ProN", "Yu Mincho", YuMincho, "Noto Serif JP", serif`). Copy the original's exact stack when it has one.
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

## Phase 1: Reconnaissance

Navigate to the target URL.

**Screenshots:** full page at 1440 and 375 (plus 390 if the site targets it) → `docs/design-references/`.

**Global extraction:** fonts (family, weight, style, `font-feature-settings`, source files), color palette, meta/OGP/favicons, global patterns (fixed header height, scrollbar, snap, keyframes, backdrop filters, smooth-scroll library, cursor effects), `lang`, the original's breakpoints (from same-origin `@media` rules), and the original's HTML outline (landmarks, heading tree) to fix in the clone if it is non-semantic.

**Interaction sweep** → `docs/research/BEHAVIORS.md`:
- Scroll first, top to bottom slowly: header changes + px threshold, reveal animations (type, distance, duration, easing, stagger), auto-switching tabs/sidebars, snap, parallax, non-native scrolling.
- Then click every tab/button/pill/card and record each state's content; hover everything and record before/after + timing; responsive at 1440 / 1024 / 768 / 375 (breakpoints, SP menu behavior).

**Page topology** → `docs/research/PAGE_TOPOLOGY.md`: sections top to bottom with FLOCSS names and the HTML5 element each root will be (`<header class="l-header">`, `<section class="p-news">`, `<article class="c-card">`…), heading outline, fixed/sticky layers and z-index, repeated patterns (→ `c-` components), each section's interaction model, which section holds the LCP element, and every native-HTML5-for-JS substitution planned.

### Heading outline snippet

```javascript
JSON.stringify({
  landmarks: [...document.querySelectorAll('header, nav, main, aside, footer, [role]')].map(e => e.tagName.toLowerCase() + (e.getAttribute('role') ? '[role=' + e.getAttribute('role') + ']' : '') + '.' + (e.className?.toString().split(' ')[0] || '')),
  headings: [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h => h.tagName + ' ' + h.textContent.trim().slice(0, 60))
});
```

### In-page vitals snippet (run on the original and on the clone)

```javascript
(() => new Promise(resolve => {
  const out = { lcp: null, lcpEl: null, cls: 0, longTasks: 0, resources: {} };
  new PerformanceObserver(l => { const e = l.getEntries().at(-1); out.lcp = Math.round(e.startTime); out.lcpEl = e.element ? e.element.tagName + '.' + e.element.className : e.url; }).observe({ type: 'largest-contentful-paint', buffered: true });
  new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) out.cls += e.value; }).observe({ type: 'layout-shift', buffered: true });
  new PerformanceObserver(l => { out.longTasks += l.getEntries().length; }).observe({ type: 'longtask', buffered: true });
  setTimeout(() => {
    for (const r of performance.getEntriesByType('resource')) { const k = r.initiatorType; out.resources[k] = (out.resources[k] || 0) + (r.transferSize || 0); }
    out.cls = +out.cls.toFixed(3); resolve(JSON.stringify(out));
  }, 4000);
}))();
```

Also Lighthouse CLI when available: `npx lighthouse <url> --form-factor=mobile --output=json --output-path=docs/research/lh-<name>.json --quiet --chrome-flags="--headless=new"`.

### Asset discovery script

```javascript
JSON.stringify({
  images: [...document.querySelectorAll('img')].map(img => ({
    src: img.currentSrc || img.src, srcset: img.srcset, sizes: img.sizes, alt: img.alt,
    natural: [img.naturalWidth, img.naturalHeight], rendered: [img.clientWidth, img.clientHeight],
    loading: img.loading, aboveFold: img.getBoundingClientRect().top < innerHeight,
    parentClasses: img.parentElement?.className, siblings: img.parentElement?.querySelectorAll('img').length || 0,
    position: getComputedStyle(img).position, zIndex: getComputedStyle(img).zIndex
  })),
  sources: [...document.querySelectorAll('picture source, video source')].map(s => ({ srcset: s.srcset, src: s.src, type: s.type, media: s.media })),
  videos: [...document.querySelectorAll('video')].map(v => ({ src: v.currentSrc || v.src, poster: v.poster, autoplay: v.autoplay, loop: v.loop, muted: v.muted })),
  iframes: [...document.querySelectorAll('iframe')].map(f => f.src),
  backgroundImages: [...document.querySelectorAll('*')].map(el => ({ el, bg: getComputedStyle(el).backgroundImage })).filter(x => x.bg && x.bg !== 'none')
    .map(x => ({ url: x.bg, element: x.el.tagName + '.' + (x.el.className?.toString().split(' ')[0] || '') })),
  fontFaces: [...document.fonts].map(f => ({ family: f.family, weight: f.weight, style: f.style, status: f.status })),
  fontFaceRules: [...document.styleSheets].flatMap(s => { try { return [...s.cssRules].filter(r => r instanceof CSSFontFaceRule).map(r => r.cssText); } catch { return []; } }),
  mediaQueries: [...new Set([...document.styleSheets].flatMap(s => { try { return [...s.cssRules].filter(r => r instanceof CSSMediaRule).map(r => r.conditionText); } catch { return []; } }))],
  meta: { lang: document.documentElement.lang, title: document.title, description: document.querySelector('meta[name="description"]')?.content, og: [...document.querySelectorAll('meta[property^="og:"], meta[name^="twitter:"]')].map(m => [m.getAttribute('property') || m.name, m.content]) },
  favicons: [...document.querySelectorAll('link[rel*="icon"], link[rel="manifest"]')].map(l => ({ rel: l.rel, href: l.href, sizes: l.sizes?.toString() })),
  scripts: [...document.scripts].map(s => s.src || '(inline ' + s.textContent.length + ' chars)'),
  libraries: { jquery: !!window.jQuery, gsap: !!window.gsap, swiper: !!window.Swiper, slick: !!window.jQuery?.fn?.slick, lenis: !!document.querySelector('.lenis'), locomotive: !!document.querySelector('[data-scroll-container]') }
});
```

`scripts` is for understanding only: identify analytics/ads/chat widgets and leave them out.

## Phase 2: Foundation (sequential, do it yourself)

1. `_reset.css` (modern, `@layer reset`, `:where()`), `_tokens.css`, `_base.css` (typography incl. JP rules, `:focus-visible`, reduced motion, `scroll-behavior`, `scroll-margin-top`, skip link), `_fonts.css` (subset woff2 `@font-face` + metric-adjusted fallback).
2. Run asset discovery; write and run `download-assets.mjs` (Node fetch, 4 parallel, retries, resolve relative + `srcset` URLs, strip query strings, log failures), then `optimize-images.mjs`.
3. JP font subsetting: collect page text (`document.body.innerText` + `alt` + `aria-label` + `title`), then `pyftsubset <font> --text-file=chars.txt --flavor=woff2 --layout-features='*'`.
4. SVG icons deduplicated → one `<symbol>` sprite.
5. `src/index.html` HTML5 shell (skeleton above) and `l-` layout files: header with SP menu as `<dialog>`, footer, container widths.
6. `build.mjs`, `measure.mjs` (Lighthouse + vitals snippet against `dist/`).
7. Verify: build, serve `dist/`, HTML5 validator zero errors, zero console errors, zero 404s, fonts render with correct `palt`/spacing, CLS 0 on the empty shell.

## Phase 3: Extract → Spec → Build, section by section

### Step 1: Extract
1. Screenshot the section at 1440 and 375 → `docs/design-references/p-<name>-{pc,sp}.png`; record rendered height at both (for `contain-intrinsic-size`).
2. Run the extraction script on the section root:

```javascript
(function(selector) {
  const el = document.querySelector(selector);
  if (!el) return JSON.stringify({ error: 'Element not found: ' + selector });
  const props = ['fontSize','fontWeight','fontFamily','fontStyle','fontFeatureSettings','lineHeight','letterSpacing','color','textAlign','textTransform','textDecoration','wordBreak','lineBreak','overflowWrap','textWrap','writingMode','backgroundColor','backgroundImage','backgroundSize','backgroundPosition','padding','margin','width','height','maxWidth','minWidth','maxHeight','minHeight','aspectRatio','display','flexDirection','flexWrap','justifyContent','alignItems','gap','gridTemplateColumns','gridTemplateRows','gridColumn','gridRow','borderRadius','border','borderTop','borderBottom','borderLeft','borderRight','outline','boxShadow','overflow','overflowX','overflowY','position','top','right','bottom','left','zIndex','opacity','transform','transition','animation','animationTimeline','cursor','objectFit','objectPosition','mixBlendMode','filter','backdropFilter','whiteSpace','textOverflow','webkitLineClamp','scrollSnapType','scrollSnapAlign'];
  const skip = new Set(['none','normal','auto','0px','rgba(0, 0, 0, 0)','0px none rgb(0, 0, 0)']);
  const styles = (e, p) => { const cs = getComputedStyle(e, p), o = {}; props.forEach(k => { const v = cs[k]; if (v && !skip.has(v)) o[k] = v; }); return o; };
  const pseudo = (e, p) => { const c = getComputedStyle(e, p).content; return c && c !== 'none' ? { content: c, ...styles(e, p) } : null; };
  const walk = (e, d) => d > 5 ? null : ({
    tag: e.tagName.toLowerCase(),
    classes: e.className?.toString().split(' ').slice(0, 5).join(' '),
    attrs: Object.fromEntries([...e.attributes].filter(a => /^(href|src|alt|aria-|role|type|name|placeholder|datetime|required|pattern|autocomplete|data-state)/.test(a.name)).map(a => [a.name, a.value])),
    text: [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).filter(Boolean).join(' ').slice(0, 300) || null,
    rect: (r => ({ w: Math.round(r.width), h: Math.round(r.height) }))(e.getBoundingClientRect()),
    styles: styles(e), before: pseudo(e, '::before'), after: pseudo(e, '::after'),
    children: [...e.children].slice(0, 25).map(c => walk(c, d + 1)).filter(Boolean)
  });
  return JSON.stringify(walk(el, 0), null, 2);
})('SELECTOR');
```

3. Multi-state: re-run after each trigger (scrolled, hovered, each tab) and record `property: A → B, trigger, transition`.
4. Content verbatim per state (text, alt, aria, `datetime`), exact full/half-width characters, intentional line breaks and the breakpoint that shows them.
5. Assets (optimized paths, `srcset` widths, `sizes`), layered images, sprite icons.
6. Semantics: decide the correct HTML5 element for the root and each part (section vs article vs div, list vs not, dl, figure, time, table) regardless of the original's div soup.
7. Complexity and reuse: anything in 2+ sections becomes a `c-` component, built once.

### Step 2: Spec — `docs/research/components/<name>.spec.md`

```markdown
# p-<name> Specification

## Overview
- Root: `<section class="p-<name>" aria-labelledby="p-<name>-title" data-module="<name>"?>`
- Files: `partials/<name>.html`, `css/object/project/_p-<name>.css`, `js/modules/<name>.js` (or "none — HTML5/CSS only")
- Screenshots: `…-pc.png`, `…-sp.png`
- Interaction model: static | click | scroll | hover | time
- Above the fold: yes/no — contains LCP element: yes/no
- Rendered height: PC …px / SP …px
- Components used: c-button--primary, c-heading--section

## HTML5 structure
<element tree with tags, FLOCSS/BEM classes, heading level, native features used (dialog, details, popover, picture, time…)>

## Computed styles (exact)
### .p-<name>
### .p-<name>__<element>

## Typography notes
- font-feature-settings, letter-spacing (em), line-height (unitless), line-breaking rules, manual breaks

## States & behaviors
### <behavior>
- Trigger / State A / State B / Transition (exact)
- Implementation (lightest that matches): HTML5 native | CSS only | CSS scroll-driven + IO fallback | JS module
- Substitution vs original: original used …, clone uses … because …
### Hover (inside @media (hover: hover))

## Per-state content

## Assets
- `<picture>` sources, widths, sizes, lazy or priority

## Text content (verbatim)

## Responsive
- 1440 / 1024 / 768 / 375, breakpoints, SP-only / PC-only elements

## Performance notes
- JS needed? size estimate; lazy-init trigger; CLS risks and prevention
```

### Step 3: Build

Dispatch one builder per spec when subagents are available (keep extracting while they work); otherwise build in order yourself. Each builder prompt contains: the full spec inline, screenshot paths, the token list, this whole coding standard (HTML5 / CSS / JP typography / JS / media), its exact target files (it writes only those), and the instruction to test its partial in a scratch HTML5 page on the local server at 1440 and 375 — validator-clean, zero console errors, no layout shift when images/fonts load.

FLOCSS scoping means builders never collide; no git worktrees needed. `c-` components are built before the `p-` sections that use them.

### Step 4: Integrate
After each section: add to topology order, rebuild `dist/`, validate HTML5, serve, confirm zero console errors / zero 404s, run the vitals snippet — CLS stays ≤ 0.05 and JS/CSS budgets hold before the next section.

## Phase 4: Assembly & performance pass

1. Final build; the LCP element is an `<img>` (convert CSS backgrounds when possible) with `fetchpriority="high"`; nothing above the fold is lazy.
2. `content-visibility: auto` on below-fold sections with measured intrinsic sizes.
3. Run `measure.mjs` (Lighthouse mobile ×3, median) and the vitals snippet; fix until every budget passes. Typical fixes: oversized images → resize/recompress; font CLS → fallback metrics; render-blocking → inline/move; long tasks → split or lazy-load.
4. Write the comparison with `PERF_BASELINE.md` into `QA_REPORT.md`.

## Phase 5: Visual QA & 納品チェック

**Visual:** screenshot original vs clone at 1440 / 1024 / 768 / 375, section by section; wrong spec → re-extract; right spec → fix code. Exercise every behavior: scroll, every tab, hovers, SP menu open/close/Esc/focus return, anchor links landing below the fixed header, resize across breakpoints, reduced motion.

**Delivery checklist (納品前チェック) — all must pass:**
- [ ] Core Web Vitals and every budget met on `dist/` (numbers in QA_REPORT)
- [ ] Lighthouse mobile: Perf ≥ 95, A11y ≥ 95, BP 100, SEO 100
- [ ] **HTML5 valid:** W3C Nu HTML Checker zero errors (`npx vnu-jar` / `java -jar vnu.jar dist/index.html`, or `npx html-validate`), no obsolete elements or attributes, no duplicate IDs
- [ ] Correct HTML5 outline: landmarks, one h1, no skipped levels, `<section>`s have headings
- [ ] Native HTML5 used where possible (dialog/details/popover/picture/time/form validation); every remaining JS module justified
- [ ] Zero console errors/warnings from our code, zero 404s
- [ ] Title, description, canonical, OGP (title/description/image/url/type), Twitter card, favicons, apple-touch-icon
- [ ] All images have appropriate `alt` and `width`/`height`
- [ ] Keyboard: everything reachable, skip link works, visible focus, dialogs trap + restore focus, Esc closes
- [ ] Text contrast ≥ 4.5:1 (report if the original itself fails)
- [ ] No horizontal overflow at 320–1920px; SP checked at 375 and 320
- [ ] JP: `palt`/letter-spacing/line-height match, headings break at phrases, 禁則 correct, subset font covers every glyph (no tofu □)
- [ ] Tel links on SP, `format-detection` set (JP)
- [ ] Reduced motion respected; hover styles only on hover-capable devices
- [ ] No trackers/ads copied; no hotlinked assets from the original's servers
- [ ] `src/` readable and commented where non-obvious; `dist/` minified with hashed assets

## Pre-build checklist (per section)
- [ ] Spec complete; all values from `getComputedStyle()`
- [ ] HTML5 element for every part decided; native features chosen over JS
- [ ] Interaction model found by scrolling before clicking
- [ ] Every state captured; hover/scroll triggers with exact timing
- [ ] Substitutions recorded
- [ ] Images: optimized paths, `srcset`/`sizes`, priority vs lazy
- [ ] Rendered heights recorded; CLS risks addressed
- [ ] Text verbatim, manual line breaks captured
- [ ] Spec ≤ ~150 lines, else split

## What NOT to do
- Don't copy the original's markup if it's div soup — rebuild it as semantic HTML5 with the same look.
- Don't write JS for what `<dialog>`, `popover`, `<details>`, `<picture>`, `scroll-snap` or form validation already do.
- Don't use obsolete/presentational HTML, inline styles or inline handlers.
- Don't copy the original's weight: jQuery, slider/animation/smooth-scroll libraries when native CSS/JS reproduces the effect.
- Don't ship full Japanese fonts or preload more than 2 font files.
- Don't lazy-load the LCP image or anything above the fold; no image without `width`/`height`.
- Don't animate layout properties or run scroll handlers without rAF/passive.
- Don't build click tabs when the original is scroll-driven (or the reverse). Scroll first.
- Don't extract only default states; don't miss overlays; don't mock up what is actually video/canvas/Lottie.
- Don't round or eyeball `letter-spacing`/`line-height` — in JP design they are the design.
- Don't write unscoped selectors, IDs for styling, or `!important`.
- Don't point builders to other docs; specs go inline.
- Don't hotlink the original's CDN; don't copy trackers.
- Don't declare done without measured numbers and a clean validator run.
- Don't test from `file://`.

## Completion report (in the user's language)

Sections and components built, spec count, assets by type with before/after weight, native HTML5 substitutions made, HTML5 validator result, Core Web Vitals and Lighthouse scores for original vs clone (table), budget status, remaining visual differences, known gaps, and the preview command (`npx serve dist`).