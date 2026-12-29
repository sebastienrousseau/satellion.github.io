<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com> -->
<!-- SPDX-License-Identifier: GPL-3.0-only -->

# satellion.com Website Runbook

Domain: satellion.com · Repository: sebastienrousseau/satellion.github.io ·
Worker: satellion
Last verified: 2026-12-08

Part 2 of `WEBSITE-STANDARD.md`, filled in for this site. Output directory:
`dist`. Security contact: the passmcp security advisory form. Retired
paths: none.

## 1. Hosting and deploy

- [x] Workers named by product and type
  (2026-12-29: `satellion` is now `satellion-site` and `satellion-preview` is now
  `satellion-site-preview`; earlier entries use the old names.)
- [x] wrangler config: preview and env.production, route satellion.com/*
  (`wrangler.jsonc`; `wrangler deploy --dry-run` for both environments,
  2026-12-08: bindings `env.ASSETS`, no error)
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (preview, 2026-12-08: `/no-such-page` 404 with the site's page,
  `/passmcp` 307 to `/passmcp/`, `/404` and `/404/` 404 through
  `worker/notFound.js`)
- [x] Deploy workflow: preview on pull requests, production from main
  (`deploy-cloudflare.yml`: dry run on pull requests, preview from
  `feat/**` pushes, production from `main` and the daily run; run
  48048565201 deployed the preview, 2026-12-08)
- [x] Deploy token created by the owner and stored as a secret
  (`CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`, set 2026-12-05)
- [ ] GitHub Pages kept as fallback until one release has shipped.
  Pending: owner zone script. `pages.yml` is removed, so Pages no longer
  deploys; the Pages site stays configured because `www.satellion.com`
  still reaches GitHub Pages for its redirect to the apex until the zone
  has the www rule.

## 2. Cloudflare zone

- [ ] DNSSEC on, DS at registrar, AD returned. Pending: owner zone
  script (2026-12-08: `dig +dnssec satellion.com @1.1.1.1` has no `ad`
  flag)
- [x] Apex and www proxied; verification records DNS-only (2026-12-08:
  both resolve to Cloudflare addresses; the Google verification records
  are TXT)
- [x] SPF -all, DMARC reject, null MX, empty DKIM (2026-12-08:
  `v=spf1 -all`; `v=DMARC1; p=reject; sp=reject`; MX `0 .`;
  `*._domainkey` `v=DKIM1; p=`)
- [x] CAA (2026-12-08: letsencrypt.org, pki.goog, ssl.com, comodoca.com,
  digicert.com, issue and issuewild)
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites.
  Pending: owner zone script (2026-12-08: `http://satellion.com/` 301 to
  `https://`; the TLS settings need the API)
- [ ] HSTS 12 months, includeSubDomains, preload; preload list submitted.
  Pending: owner zone script (2026-12-08: the header is
  `max-age=31536000; includeSubDomains; preload`; the preload list
  submission is not verified)
- [x] Redirect 1: retired paths (none). Not applicable: no path has been
  retired.
- [ ] Redirect 2: www to apex, one hop, both schemes. Pending: owner zone
  script (2026-12-08: `http://www.satellion.com/passmcp/?q=1` 301 to
  `https://www.satellion.com/passmcp/?q=1`, then GitHub Pages 301 to the
  apex: two hops)
- [ ] Redirect 3: /index.html to directory. Pending: owner zone script
  (2026-12-08: `/passmcp/index.html` answers 200 on GitHub Pages and 307
  on the Worker)
- [ ] Redirect 4: trailing slash. Pending: owner zone script (the Worker
  answers 307; the rule makes it one 301)
- [ ] Security headers rule, CSP covering every third-party host.
  Pending: owner zone script (2026-12-08: HSTS, `nosniff`,
  `Referrer-Policy`, `Permissions-Policy` and `X-Frame-Options: DENY`
  are set; no `Content-Security-Policy` response header, every page
  carries `_layouts/partials/csp.html` as a meta policy)
- [ ] Cache rule for fingerprinted assets. Pending: owner zone script
- [ ] WAF managed rules and the scanner/method block rule. Pending: owner
  zone script
- [ ] Rate limit, log read after one week. Pending: owner zone script
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off.
  Pending: owner zone script
- [ ] security.txt: Contact, Policy, Expires. Pending: owner zone script.
  The site publishes `/.well-known/security.txt` with Contact
  `https://github.com/sebastienrousseau/passmcp/security/advisories/new`,
  Policy `https://github.com/sebastienrousseau/passmcp/security/policy`
  and Expires 2027-09-27 (preview, 2026-12-08), but on satellion.com
  Cloudflare's own security.txt answers that path first, with a personal
  mail address and Expires 2027-10-30. `/security.txt` serves the site's
  file.

## 3. Build

- [x] ssg at the latest release, pinned in mise (0.0.77, the latest
  release on 2026-12-08; `mise.toml` `"cargo:ssg" = "0.0.77"`; CI
  installs the release archive and checks SHA-256
  `4e2633b0eb55bdfeac9f585e1b1f32a8f5d4b12fcf6eaaa36593982db5a55452`)
- [x] Post-build script idempotent; drops unpublished outputs
  (`scripts/publish_404.py`, tested to leave the tree unchanged on a
  second run; `CNAME` is no longer written and SSG's caches are listed
  in `dist/.assetsignore`: `/.ssg-plugin-cache.json` and `/.meta` 404 on
  the preview)
- [x] No development host in the output (preview `/`, `/passmcp/`,
  `/404.html`: no `127.0.0.1` or `localhost`)

## 4. Pages and SEO

- [x] Canonical, og:url, hreflang, sitemap and links use /x/ (75 sitemap
  URLs, each 200 on the preview with no redirect, 2026-12-08)
- [x] Titles <= 60, descriptions 110 to 160, unique (SSG's quality gate,
  every pillar passing, in `make core`)
- [x] One h1 per page (`dist/index.html`, `dist/passmcp/index.html`,
  `dist/404.html`: one each; SSG's accessibility report is empty)
- [x] noindex on 404, thank-you and retired pages; not in the sitemap
  (`404.html` carries `noindex, follow` and is in no sitemap or feed; the
  site has no form and no retired page)
- [x] JSON-LD valid (SSG's quality gate)
- [x] llms.txt (200 on the preview)
- [ ] Every external link 200; forms post to real endpoints. Pending:
  `docs-lint.yml`'s link check runs on the pull request; the site has no
  form
- [x] Image alt, width and height; social cards (SSG's accessibility
  report is empty; `images/satellion-card.png` and
  `images/passmcp-card.png` are the cards). Images are served from the
  site's own origin: none of them is on cloudcdn.pro yet.

## 5. Search consoles

- [ ] Google Search Console verified; sitemap submitted; old ones
  removed. Pending: owner (two `google-site-verification` TXT records
  exist)
- [ ] Bing Webmaster Tools verified; sitemap submitted. Pending: owner
- [ ] Ahrefs Webmaster Tools verified; site audit run. Pending: owner
- [ ] Fixed issues sent for validation after the release. Pending: owner

## 6. Release

- [ ] feat/v0.0.12 pull request, preview checked, merged. Preview checked
  2026-12-08 (see Log); merge pending.

## 7. Verification (live domain, after deploy)

- [ ] Every check in WEBSITE-STANDARD.md section 7 passes. Pending: the
  production deploy and the owner zone script.

## Log

- 2026-12-08: preview Worker
  `satellion-preview.team-rousseau-account.workers.dev` deployed from
  `feat/v0.0.12` (run 48048565201). `/` 200, `/no-such-page` 404 with
  the site's page and `noindex, follow`, `/404` and `/404/` 404,
  `/passmcp` 307 to `/passmcp/`, `/passmcp/docs/`, `/passmcp/sample/`,
  `/passmcp-graph/demo/`, `/graph/v1/`, `/.well-known/security.txt`,
  `/sitemap.xml`, `/llms.txt` and `/coverage.json` 200; all 75 sitemap
  URLs 200; `/passmcp-lsp?go-get=1` carries its `go-import` meta.
- 2026-12-08: live zone read with `dig` and `curl` (section 2 evidence).
