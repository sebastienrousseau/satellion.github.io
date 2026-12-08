---
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: GPL-3.0-only
name: "Satellion"
title: "satellion.com/passmcp-reporting/integrations/agentgateway-extmcp"
description: "The agentgateway processor that gates MCP backends on passmcp attestations, verified offline."
author: "Sebastien Rousseau"
date: "2026-09-28"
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
footer_project_links: '<li><a href="https://github.com/sebastienrousseau/passmcp-reporting" rel="noopener">Source on GitHub</a></li><li><a href="https://github.com/sebastienrousseau/passmcp-reporting/blob/main/SECURITY.md" rel="noopener">Security policy</a></li><li><a href="/.well-known/security.txt">security.txt</a></li>'
footer_license: "The processor is part of passmcp-reporting, released under Apache-2.0."
# A nested module of passmcp-reporting: Go fetches this path, maps it to the
# repository root below, and reads the tags prefixed
# integrations/agentgateway-extmcp/ (integrations/agentgateway-extmcp/v0.0.7),
# not the root's own tags.
go_import: "satellion.com/passmcp-reporting git https://github.com/sebastienrousseau/passmcp-reporting"
go_source: "satellion.com/passmcp-reporting https://github.com/sebastienrousseau/passmcp-reporting https://github.com/sebastienrousseau/passmcp-reporting/tree/main{/dir} https://github.com/sebastienrousseau/passmcp-reporting/blob/main{/dir}/{file}#L{line}"
eyebrow: "Go module"
headline: "satellion.com/passmcp-reporting/integrations/agentgateway-extmcp"
lead: "The agentgateway processor that gates MCP backends on passmcp attestations, verified offline at startup and again on each reload (SIGHUP or -reload-interval)."
---

```sh
go install satellion.com/passmcp-reporting/integrations/agentgateway-extmcp/cmd/agentgateway-extmcp@v0.0.11
```

- Module: [satellion.com/passmcp-reporting](/passmcp-reporting/)
- Source: [integrations/agentgateway-extmcp](https://github.com/sebastienrousseau/passmcp-reporting/tree/main/integrations/agentgateway-extmcp)
