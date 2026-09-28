# clone-website-vanilla — Claude Skill

Reverse-engineer a website from its URL and rebuild it as a pixel-perfect clone in **semantic HTML5, modern CSS and vanilla JavaScript** — coded to Japanese web-production standards (FLOCSS, Japanese typography, 納品 checklist) with **Core Web Vitals as the top priority**.

## Highlights

- **HTML5 only, no framework** — validates with the W3C Nu HTML Checker; native `<dialog>`, `popover`, `<details name>`, `<picture>`, `scroll-snap` and form validation instead of JS.
- **Performance budget** — LCP ≤ 2.0 s, CLS ≤ 0.05, INP ≤ 100 ms, Lighthouse ≥ 95, our JS ≤ 15 KB gzip, critical CSS ≤ 14 KB inlined.
- **Japanese standard** — FLOCSS (`l-` `c-` `p-` `u-` `is-` `js-`) + cascade layers, `palt` / letter-spacing / line-height fidelity, `word-break: auto-phrase`, subset Japanese fonts, SP 375 / PC 1440.
- **Foreman workflow** — recon → interaction sweep → per-section spec files → parallel builders → assembly → measured QA against the original's baseline.

## Install

**Claude Code** (per project or globally):

```bash
# project
mkdir -p .claude/skills && cp -r skills/clone-website-vanilla .claude/skills/
# global
mkdir -p ~/.claude/skills && cp -r skills/clone-website-vanilla ~/.claude/skills/
```

**Claude.ai / Claude app**: Settings → Capabilities → Skills → upload a zip of the `skills/clone-website-vanilla` folder.

## Usage

```
/clone-website-vanilla https://example.com
```

Requires browser automation (Claude in Chrome / Chrome MCP, the built-in browser, or Playwright) and Node 18+.

## Responsible use

For learning, rebuilding your own site, or sites you have the right to copy. The skill refuses impersonation (look-alike login/payment pages) and never copies trackers or hotlinks the original's assets.

## Credits

Workflow inspired by [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template) (MIT).

## License

MIT
