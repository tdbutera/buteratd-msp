# net.buteranet.com

Source for the **ButeraNet Solutions** company site, served at <https://net.buteranet.com> by GitHub Pages (DNS at Cloudflare, not proxied). Deploys automatically on push to `main`.

## What this is

A static multi-page site. Seventeen live pages share one stylesheet, `assets/bn.css`, and inline their own SVG diagrams. The root-level `.html` files (`faq.html`, `pricing.html`, `case-studies.html`) are redirect stubs for the retired single-page layout and point at the current pages. Never add a root stub with the same name as a folder: GitHub Pages serves `about.html` for `/about`, which hides the real page.

## Theme (BNS, 2026-09-26)

The site follows the BNS brand board. The palette authority is the BNS brand board; the CSS custom properties at the top of `assets/bn.css` are the site's copy of it and are the only place the values are set in this repo. Gold text on light backgrounds uses the darker gold token for contrast; the accent tokens keep their v2.0 names (`--blue`, `--blue-l`) as aliases so the pages did not need re-plumbing.

Type is Montserrat 300 / 400 / 600, self-hosted in `assets/fonts/` under the SIL Open Font License. Logo files live in `assets/brand/`: `bns-logo-primary.svg` (light backgrounds), `bns-logo-reversed.svg` (dark backgrounds), and the `bns-mark` monogram variants for small applications. Favicons and the Open Graph image (`og-image.png`) are generated from the same files.

## Repo contents

| Path | Purpose |
|---|---|
| `index.html`, `services/`, `industries/`, `work/`, `field-notes/` (four notes), `about/`, `contact/`, `privacy/`, `terms/` | The live pages |
| `assets/bn.css` | The one stylesheet |
| `assets/site.js` | The small-screen menu, on every page |
| `assets/request.js` | Contact page only: writes the assessment request as an email in the visitor's own email app. Sends and stores nothing |
| `assets/brand/`, `assets/fonts/` | Logo set and typefaces |
| `404.html` | Not-found page |
| `CNAME` | GitHub Pages custom-domain binding |
| `robots.txt`, `sitemap.xml` | Crawl directives and sitemap |

## Before merging

Run `python _tools/check_site.py` (no install needed). It fails on broken links and anchors, em-dashes, `[CONFIRM` slots, "engineer" as a self-description, round-the-clock claims, bad canonicals, pages missing from the sitemap and structured data that does not parse.

No `[CONFIRM` placeholder may remain: `git grep -n "\[CONFIRM"` must return nothing. The `.confirm` style exists only to make them impossible to miss in review.

## Local development

Serve the folder from its root so absolute asset paths resolve, for example `python -m http.server 8000`, then open <http://localhost:8000/>. No build step.

## Deploy

```bash
git switch -c my-change
git commit -am "describe the change"
git push -u origin my-change
```

Open a pull request and review it. Merging it to `main` publishes the site within a minute or two. To undo, revert the merge.
