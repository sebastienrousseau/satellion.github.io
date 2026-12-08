---
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: GPL-3.0-only
name: "Satellion"
title: "satellion.com/passmcp-census"
description: "The passmcp reliability census: aggregate figures about the MCP Registry's remote servers, each checked read-only and without credentials by a released passmcp, with the methodology, the disclosure log and the command that reproduces them. No edition has been published yet."
author: "Sebastien Rousseau"
date: "2026-09-29"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
copyright_year: "2026"
theme_style: "style-company"
theme-color: "#214186"
footer_note: "Evidence you can check, not claims you have to trust."
og_locale: "en_GB"
og_image_width: "1200"
og_image_height: "630"
copyright_holder: "Sebastien Rousseau"
copyright_url: "https://sebastienrousseau.com/"
og_image: "https://satellion.com/images/satellion-card.png"
favicon_ico: "/brand/satellion/favicon.ico"
favicon_svg: "/brand/satellion/favicon.svg"
apple_touch_icon: "/brand/satellion/apple-touch-icon.png"
brand_href: "/"
brand_label: "Satellion home"
brand_class: "brand-wordmark"
brand_logo: "/brand/satellion/logo.svg"
brand_logo_dark: "/brand/satellion/logo-dark.svg"
brand_logo_class: "wordmark-logo"
brand_logo_width: "148"
brand_logo_height: "104"
nav_links: '<a href="/#build">What we build</a><a href="/#ecosystem">Family</a><a href="/#principles">How we work</a><a href="/#trust">Trust</a><a href="/passmcp/docs/">Docs</a><a href="https://github.com/sebastienrousseau/passmcp" rel="noopener">GitHub</a><a class="nav-cta" href="/passmcp/">passmcp</a>'
footer_brand: "Satellion"
footer_logo: "/brand/satellion/mark.svg"
footer_logo_dark: "/brand/satellion/mark-dark.svg"
footer_logo_class: "footer-mark"
footer_logo_width: "32"
footer_logo_height: "32"
footer_links_title: "Tools"
footer_links: '<li><a href="/passmcp/">passmcp</a></li><li><a href="/passmcp/docs/">Documentation</a></li><li><a href="/attestation/mcp-evaluation/v1/">Attestation format</a></li><li><a href="https://github.com/sebastienrousseau/passmcp-registry" rel="noopener">Public scorecard</a></li>'
footer_project_title: "Project"
footer_project_links: '<li><a href="https://github.com/sebastienrousseau/passmcp-census" rel="noopener">Source on GitHub</a></li><li><a href="https://github.com/sebastienrousseau/passmcp-census/blob/main/SECURITY.md" rel="noopener">Security policy</a></li><li><a href="/.well-known/security.txt">security.txt</a></li>'
footer_license: "passmcp-census's code is released under Apache-2.0, and its census data under CC-BY-4.0."
# Go resolves the module path satellion.com/passmcp-census from these two tags.
go_import: "satellion.com/passmcp-census git https://github.com/sebastienrousseau/passmcp-census"
go_source: "satellion.com/passmcp-census https://github.com/sebastienrousseau/passmcp-census https://github.com/sebastienrousseau/passmcp-census/tree/main{/dir} https://github.com/sebastienrousseau/passmcp-census/blob/main{/dir}/{file}#L{line}"
eyebrow: "Go module"
headline: "satellion.com/passmcp-census"
lead: "The passmcp reliability census: aggregate figures about the MCP Registry's remote servers, each checked read-only and without credentials by a released passmcp, with the methodology, the disclosure log and the command that reproduces them. No edition has been published yet."
---

```sh
go install satellion.com/passmcp-census/cmd/passmcp-census@v0.0.11
```

- Source: [github.com/sebastienrousseau/passmcp-census](https://github.com/sebastienrousseau/passmcp-census)
- API documentation: [pkg.go.dev/satellion.com/passmcp-census](https://pkg.go.dev/satellion.com/passmcp-census)
