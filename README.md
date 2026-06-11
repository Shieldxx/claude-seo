![Stashpeak SEO terminal banner: command palette with /seo audit, /seo schema, /seo geo, /seo eu, system line showing 26 sub-skills, 271 tests, 8 MCP servers](assets/banner.svg)

# Stashpeak SEO — SEO Analysis Plugin for Claude Code

**Stashpeak SEO is an open-source SEO analysis plugin for [Claude Code](https://claude.ai/claude-code).** It runs 26 sub-skills and 19 specialist agents in parallel across technical SEO, content quality (E-E-A-T), Schema.org markup, AI search optimization (GEO), local SEO, e-commerce, international SEO, and EU/Czech compliance. Every audit produces a prioritized action plan with falsifiable recommendations grounded in primary-source guidance from Google.

[![CI](https://github.com/Shieldxx/claude-seo/actions/workflows/ci.yml/badge.svg)](https://github.com/Shieldxx/claude-seo/actions/workflows/ci.yml)
[![Claude Code Skill](https://img.shields.io/badge/Claude%20Code-Skill-blue)](https://claude.ai/claude-code)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Version](https://img.shields.io/github/v/release/Shieldxx/claude-seo)](https://github.com/Shieldxx/claude-seo/releases)
[![Tests](https://img.shields.io/badge/tests-271%20passing-brightgreen)](tests/)

> Maintained by [Stashpeak](https://github.com/Stashpeak). Forked from [`AgriciDaniel/claude-seo`](https://github.com/AgriciDaniel/claude-seo) (MIT). The Stashpeak fork adds EU/Czech compliance (`/seo eu`), Windows + non-Latin-1 portability fixes, and Stashpeak branding.

### Why Stashpeak SEO

- **AI-search first.** Aligned with [Google's AI Optimization Guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). Question-based citability scoring, primary-source evidence on llms.txt, IPTC `TrainedAlgorithmicMedia` for AI-generated product images, agent-friendly page checks per [web.dev](https://web.dev/).
- **EU + Czech ready.** GDPR / cookie-consent auditing, mandatory legal pages, business identity in schema (IČO/DIČ/EU VAT), and the Czech search market (Seznam, Zboží/Heureka, cs-CZ) via `/seo eu`.
- **Parallel execution.** Full site audits spawn up to 15 specialist agents simultaneously. Site-level audits complete in minutes rather than hours.
- **Falsifiable, not promotional.** Every recommendation carries the first-principle observation it rests on, its dependency relationships, an explicit "how would we know this failed?" check, and a leading indicator. See [Methodology](#methodology).

## Who this is for

- **SEO agencies running 5+ client sites.** Replace quarterly deep audits with weekly automated runs. Same team capacity, 4× audit cadence, every recommendation comes with a falsifiability check the client can verify.
- **In-house SEO leads at SaaS / publisher / e-commerce companies.** Second-pair-of-eyes before executive reviews. Catches what GSC and Lighthouse hide: schema deprecation, AI-citability gaps, expired-domain heritage risk, parasite-SEO exposure, machine-translation drift.
- **Czech and EU site owners.** GDPR/cookie-consent exposure, mandatory legal pages, IČO/DIČ/VAT in schema, and Seznam/Zboží/Heureka market fit in one pass.
- **Freelance SEO consultants.** Anchor day-one client scope with a 15-minute audit and a real 0-100 score.

![Stashpeak SEO /seo command demo in Claude Code terminal](screenshots/seo-command-demo.gif)

Run a full audit and watch parallel agents fan out across the site:

![Stashpeak SEO /seo audit demo: parallel subagents producing a prioritized action plan](screenshots/seo-audit-demo.gif)

## Table of Contents

- [Who this is for](#who-this-is-for)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Commands](#commands)
- [Features](#features)
- [Compared to manual / agency / commercial tools](#compared-to-manual--agency--commercial-tools)
- [Use cases](#use-cases)
- [Sample Output](#sample-output)
- [Architecture](#architecture)
- [Methodology](#methodology)
- [What's New in v2](#whats-new-in-v2)
- [Limitations](#limitations)
- [Requirements](#requirements)
- [Uninstall](#uninstall)
- [Extensions](#extensions)
- [Ecosystem](#ecosystem)
- [Documentation](#documentation)
- [FAQ](#faq)
- [Community Contributors](#community-contributors)
- [License](#license)
- [Contributing](#contributing)
- [Maintainer](#maintainer)

## Installation

### Plugin Install (Claude Code 1.0.33+)

The fastest path. One-time marketplace add, then plugin install:

```bash
/plugin marketplace add Shieldxx/claude-seo
/plugin install claude-seo@stashpeak-claude-seo
```

### Manual Install (Unix / macOS / Linux)

```bash
git clone --depth 1 https://github.com/Shieldxx/claude-seo.git
bash claude-seo/install.sh
```

<details>
<summary>One-liner (curl, review then run)</summary>

```bash
curl -fsSL https://raw.githubusercontent.com/Shieldxx/claude-seo/main/install.sh > install.sh
cat install.sh        # review before running
bash install.sh
rm install.sh
```

</details>

### Windows (PowerShell)

```powershell
git clone --depth 1 https://github.com/Shieldxx/claude-seo.git
powershell -ExecutionPolicy Bypass -File claude-seo\install.ps1
```

> **Why `git clone` instead of `irm | iex`?** Claude Code's own security guardrails flag `irm ... | iex` as a supply chain risk: downloading and executing remote code without verification. The `git clone` approach lets you inspect `claude-seo\install.ps1` before running it.

> **Note for Windows + Czech/German/Polish sites.** The Stashpeak fork fixes a class of Windows + non-Latin-1 encoding bugs (drift baselines and the manifest test) that affect sites with diacritics.

## Quick Start

```bash
# Start Claude Code
claude

# Full site audit: parallel sub-agents produce a prioritized action plan
/seo audit https://example.com

# Deep single-page analysis: on-page elements, content quality, schema
/seo page https://example.com/about

# Schema markup audit: detect, validate, generate
/seo schema https://example.com

# AI search optimization: passage citability + primary-source-aligned recommendations
/seo geo https://example.com

# EU compliance + Czech market: GDPR/consent, legal pages, IČO/DIČ/VAT, Seznam/Zboží
/seo eu cz https://example.cz
```

## Commands

26 sub-skills grouped into audit, content, schema, technical, AI search, local + maps, commerce + intl, EU compliance, and extensions. Full reference in [docs/COMMANDS.md](docs/COMMANDS.md).

| Command | Description |
|---------|-------------|
| `/seo audit <url>` | Full website audit with parallel sub-agent delegation |
| `/seo page <url>` | Deep single-page analysis |
| `/seo technical <url>` | Technical SEO audit across 9 categories |
| `/seo content <url>` | E-E-A-T and content quality analysis |
| `/seo schema <url>` | Detect, validate, and generate Schema.org markup |
| `/seo geo <url>` | AI Overviews / Generative Engine Optimization |
| `/seo sitemap <url \| generate>` | Analyze or generate XML sitemaps |
| `/seo images <url>` | Image optimization analysis |
| `/seo plan <type>` | Strategic SEO planning (saas, local, ecommerce, publisher, agency) |
| `/seo programmatic <url>` | Programmatic SEO analysis and planning |
| `/seo competitor-pages <url>` | Competitor comparison page generation |
| `/seo local <url>` | Local SEO analysis (GBP, citations, reviews, map pack) |
| `/seo maps [command]` | Maps intelligence (geo-grid, GBP audit, reviews, competitors) |
| `/seo hreflang <url>` | Hreflang / i18n SEO audit and generation |
| `/seo eu <url>` | EU compliance: GDPR/cookie consent, legal pages, business identity schema |
| `/seo eu cz <url>` | EU audit + Czech market (Seznam, Zboží/Heureka, cs-CZ, citations) |
| `/seo google [command]` | Google SEO APIs (GSC, PageSpeed, CrUX, Indexing, GA4, PDF reports) |
| `/seo backlinks <url>` | Backlink profile analysis (Moz, Bing, Common Crawl) |
| `/seo cluster <keyword>` | SERP-based semantic clustering |
| `/seo sxo <url>` | Search Experience Optimization (page-type, user stories, personas) |
| `/seo drift baseline \| compare \| history <url>` | SEO drift monitoring with SQLite snapshots |
| `/seo ecommerce <url>` | E-commerce SEO and marketplace intelligence |
| `/seo flow [stage]` | FLOW framework prompts (CC BY 4.0, evidence-led) |
| `/seo firecrawl [command] <url>` | Full-site crawling (extension) |
| `/seo dataforseo [command]` | Live SEO data (extension) |
| `/seo image-gen [use-case]` | AI image generation for SEO assets (extension) |

## Features

### What Core Web Vitals does Stashpeak SEO check?

Stashpeak SEO measures the current three Core Web Vitals: **LCP** (Largest Contentful Paint, target under 2.5s), **INP** (Interaction to Next Paint, target under 200ms), and **CLS** (Cumulative Layout Shift, target under 0.1). [INP replaced FID](https://web.dev/articles/inp) on March 12, 2024; FID was removed from all Chrome tools (CrUX API, PageSpeed Insights, Lighthouse) on September 9, 2024, and Stashpeak SEO never references FID. Field data comes from the Chrome User Experience Report (CrUX) when available; lab data falls back to Lighthouse via PageSpeed Insights. LCP can be decomposed into subparts (TTFB, load delay, load duration, render delay) via the `/seo google` CrUX integration to localize bottlenecks. Mobile and desktop are measured separately. CrUX History (25-week trend) is included in the Tier 0 free credential set.

### How does Stashpeak SEO assess E-E-A-T?

E-E-A-T (Experience, Expertise, Authoritativeness, Trustworthiness) is evaluated against the Search Quality Rater Guidelines, last updated September 2025 with YMYL expanded to include political and social topics. Experience signals: original research, case studies, first-hand photos. Expertise: author credentials and topical depth. Authoritativeness: external citations and brand mentions. Trustworthiness, the most heavily weighted of the four: contact info, secure HTTPS, transparent corrections, date stamps. Before scoring sub-factors, Stashpeak SEO applies Google's own Who / How / Why heuristic from the [helpful-content guide](https://developers.google.com/search/docs/fundamentals/creating-helpful-content). Generative AI content is fine if it meets Search Essentials; it crosses into spam when used to scale low-value pages, which `seo-content humanize` and `seo-content verify` are designed to detect.

### What Schema.org types does Stashpeak SEO support?

JSON-LD is the preferred format (Google's stated preference). Active types detected, validated, and generated: Organization, LocalBusiness, Article, BlogPosting, NewsArticle, Product, ProductGroup, Offer, Review, AggregateRating, BreadcrumbList, WebSite, WebPage, Person, ProfilePage, ContactPage, VideoObject, ImageObject, Event, JobPosting, Course, DiscussionForumPosting, Reservation, OrderAction, plus video and specialized types. Business-identity fields for EU entities (`legalName`, `taxID`, `vatID`, `identifier` for IČO/DIČ/VAT) are audited by `/seo eu`. Restricted: FAQ (government and healthcare authority sites only since August 2023). Deprecated and never recommended: HowTo (rich results removed September 2023), SpecialAnnouncement (July 2025), ClaimReview, VehicleListing, EstimatedSalary, LearningVideo, CourseInfo carousel (all retired June 2025). Replacement guidance: [skills/seo-schema/references/deprecated-types-2024-2026.md](skills/seo-schema/references/deprecated-types-2024-2026.md).

### How does Stashpeak SEO optimize for AI search?

Aligned with [Google's AI Optimization Guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), which states that "AEO" and "GEO" are rebranded labels for SEO. AI Overviews and AI Mode are grounded in the same ranking systems as classic Search; pages must be indexed and eligible for snippet display to appear in any AI feature. Stashpeak SEO scores passage citability (optimal 134-167 word self-contained answer blocks), question-based heading hierarchy, attribution density, structured data coverage, and entity presence across Wikipedia, Reddit, YouTube, and LinkedIn. The `seo-geo` skill includes evidence-based reframes of three popular myths: llms.txt is not currently a citation lever ([primary-source evidence](skills/seo-geo/references/llmstxt-evidence.md)), content chunking is not required, and AI-specific keyword rewriting is unnecessary because synonym understanding is sufficient.

### How does Stashpeak SEO handle EU and Czech compliance?

The `/seo eu` skill audits the gaps the core skills don't cover. **Cookie consent / GDPR**: detects consent management platforms and flags analytics/advertising trackers that fire with no CMP and no Consent Mode v2 default (the most common ePrivacy violation), via `scripts/eu_consent_check.py`. **Legal pages**: privacy policy, cookie policy, terms, and the country-specific mandatory page (Impressum, Mentions légales, Zásady ochrany osobních údajů), with cross-language parity checks. **Business identity**: `legalName` / `taxID` / `vatID` / `identifier` in JSON-LD per EU jurisdiction. **Czech market** (`/seo eu cz`): SeznamBot crawl access, Zboží.cz / Heureka.cz feeds, cs-CZ number/date/currency formatting, and Czech citations (Firmy.cz, ČOI). Reuse-first: it delegates hreflang to `seo-hreflang`, NAP to `seo-local`, and DMA/Consent Mode reporting impact to `seo-google`.

### Which Google SEO APIs does Stashpeak SEO integrate with?

A 4-tier credential system lets you start with zero keys and add data as needed. Every tier delivers real value at its level:

| Tier | Credentials | APIs Unlocked |
|------|------|------|
| 0 | API key | PageSpeed Insights, CrUX, CrUX History (25-week trends) |
| 1 | + OAuth or Service Account | + Search Console (queries, URL Inspection, sitemap status), Indexing API |
| 2 | + GA4 property config | + GA4 organic traffic, top landing pages, device / country breakdown |
| 3 | + Ads developer token | + Keyword Planner search volume and competition data |

PDF reports are generated via [WeasyPrint](https://weasyprint.org/) (A4 layout) with matplotlib charts at 200 DPI. Run `/seo google setup` for the credential wizard. All credentials live under `~/.config/claude-seo/` with `0o600` permissions; nothing is checked into the repo.

### How does Stashpeak SEO handle local SEO?

Three layers. **Google Business Profile signals**: categories, hours, photos, posts, products, attributes. **NAP consistency** across citations: name, address, phone matched against major directories with deviation flagging. **Review intelligence**: rating trends, sentiment, response coverage. For multi-location businesses, a 30-page warning threshold and a 50-page hard stop prevent doorway-page violations (configurable). The `/seo maps` workflow adds geo-grid rank tracking, GBP profile auditing, and competitor radius mapping. Local schema generation covers `LocalBusiness` with all required and recommended properties. Phase F (v2) added a GBP deprecation linter that detects retired chat-field references and `.business.site` URLs.

## Compared to manual / agency / commercial tools

| | Manual audit | Agency engagement | Commercial SEO audit tool | **Stashpeak SEO** |
|---|---|---|---|---|
| **Time per audit** | 4-8 hrs senior SEO time | 1-3 weeks turnaround | 10-45 min crawl + report | **10-15 min** |
| **Cost** | High (billable hours) | $2k-$15k+ project | $99-$999/mo subscription | **Free plugin + Claude Code subscription** |
| **Repeatable** | Inconsistent across analysts | Inconsistent across engagements | Yes | **Yes, deterministic + scriptable** |
| **Output format** | Wall-of-findings PDF | Branded slide deck | Web dashboard, CSV exports | **Markdown + PDF + JSON, local files** |
| **Data leaves machine?** | No (your spreadsheet) | Yes (sent to agency) | Yes (uploaded to vendor) | **No, fully local by default** |
| **EU / Czech compliance** | Manual | Varies | Rare | **Built in (`/seo eu`)** |
| **Lock-in** | None | High | High (data-exit friction) | **None. MIT, your files.** |
| **AI search awareness** | Depends on analyst | Depends on seniority | Lagging (6-12 mo behind) | **Google AI Optimization Guide (May 2026), Sept 2025 QRG, INP-not-FID, GEO/AEO=SEO reframe** |
| **Falsifiability per finding** | No | No | No | **Yes. Every recommendation carries a "how would we know this failed?" check + leading indicator** |

> Cost benchmarks: manual audit assumes a senior SEO consultant at typical agency billable rates; commercial-tool subscriptions reflect published mid-tier pricing across the SEO audit category (Ahrefs, Semrush, Sitebulb, Screaming Frog). Your numbers may differ.

## Use cases

**SEO agency lead running 10 client sites.** Replaces the quarterly "deep audit" ritual with a weekly Monday-morning `/seo audit` run per site. Time to deliver a client health-score email drops from 4 hours to 12 minutes. The drift baseline catches regressions between audits so the conversation moves from "look at this snapshot" to "here is what changed this week."

**Czech e-commerce owner.** Runs `/seo eu cz` before launch: confirms SeznamBot isn't blocked, GA4/Meta Pixel gate on consent, IČO/DIČ are in the Organization schema, and the Heureka/Zboží feeds and obchodní podmínky / 14-day withdrawal pages exist.

**In-house SEO lead at a 50-person SaaS company.** Runs `/seo audit` 24 hours before each quarterly business review. Catches the items the platform UI buries (broken canonical chains, schema deprecation after Google's June 2025 retirement wave, AI-citability gaps) before the CMO asks why organic traffic is down.

## Sample Output

Stashpeak SEO writes real markdown reports as its primary deliverable. Audit outputs include `FULL-AUDIT-REPORT.md` (umbrella audit), `GEO-ANALYSIS.md` (AI-search readiness), `LOCAL-SEO-ANALYSIS.md` (GBP and citations), and a production PDF via WeasyPrint + matplotlib (cover, TOC, executive summary, data sections, recommendations, methodology).

<details>
<summary><code>SCHEMA-REPORT.md</code>: shape of a real audit</summary>

```markdown
# Schema Markup Report: example.com/about

**Format Detected:** JSON-LD (3 blocks) | No Microdata | No RDFa

## Summary

| Metric | Value |
|--------|-------|
| **JSON-LD Blocks** | 3 |
| **Schema Types** | Organization, WebSite, SoftwareApplication |
| **Critical Issues** | 2 |
| **Warnings** | 5 |
| **Passed Checks** | 18 |
| **Overall Grade** | B+ (solid foundation, actionable gaps) |
```

</details>

## Architecture

![Stashpeak SEO system architecture: /seo audit enters the orchestrator, fans out to 26 sub-skills and parallel audit agents, converges through the scoring engine into a prioritized report](assets/diagrams/01-architecture-B.svg)

The plugin follows the [Agent Skills standard](https://docs.claude.com/en/docs/claude-code/skills) with a 3-layer architecture (directive, orchestration, execution). Skills and agents are auto-discovered from `skills/seo-*/` and `agents/seo-*.md`. The orchestrator (`skills/seo/SKILL.md`) handles industry detection, parallel sub-agent dispatch up to 15 simultaneously, and synthesis through the [10-principle framework](#methodology) before emitting the action plan. Full architecture: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Methodology

Every audit walks 10 principles grouped into four phases. Each emitted recommendation carries four fields: the first-principle observation it rests on, its dependency relationship to other recommendations, a "how would we know this failed?" check, and a leading indicator to monitor.

| Phase | Principles | What it does |
|---|---|---|
| **PERCEIVE** | OBSERVE (external) · OBSERVE (internal) · LISTEN | Collect raw signals; audit your own assumptions; read what the SERP, the brand voice, and the community actually say |
| **ANALYZE** | THINK · CONNECT (lateral) · CONNECT (system) | Reduce to first principles; find non-obvious cross-skill links; sequence into a dependency graph |
| **VALIDATE** | FEEL · ACCEPT | Pressure-test against UX, brand voice, operator capacity; surface falsifiability |
| **ACT** | CREATE · GROW | Ship the artifact; set the feedback loop for the next audit |

Full methodology: [skills/seo/references/thinking-framework.md](skills/seo/references/thinking-framework.md).

## What's New in v2

v2.0.0 was the largest release in the plugin's history (six build phases). The Stashpeak fork continues on top of it:

- **v2.0.1 (Stashpeak):** `seo-eu` — EU & Czech compliance + market sub-skill (GDPR/consent scanner, legal pages, IČO/DIČ/VAT schema, Seznam/Zboží/Heureka, cs-CZ). Windows + non-Latin-1 portability fixes (drift baselines, manifest test). Stashpeak branding.
- **Phase A: Headless rendering everywhere.** Shared `scripts/render_page.py` with Playwright Chromium plus trafilatura and htmldate. Every audit subagent gets SPA-aware fetching via `--render auto`.
- **Phase B: QRG-aligned content quality gates.** Filler detector and AI-pattern humanizer, claim-verification scanner, expired-domain heritage check via WHOIS.
- **Phase C: Technical and CWV depth.** LCP subparts via CrUX, Speculation Rules and bfcache detection, IndexNow submitter for Bing / Yandex / Seznam / Naver, Unlighthouse wrapper.
- **Phase D: Schema completeness.** Four explicit generators (Reservation, OrderAction, DiscussionForumPosting, ProfilePage), e-commerce schema validator, dual validator.
- **Phase E: AI search reframing and 5 new MCP extensions.** Ahrefs, SE Ranking, Profound, Bing Webmaster, Unlighthouse, plus the parasite-SEO risk scanner.
- **Phase F: Local, international, and privacy polish.** GBP deprecation linter, DMA consent-mode-v2 diagnostic, machine-translation QA flag per January 2025 QRG.

Test coverage: 271 passing. Full migration notes: [docs/MIGRATION-v1-to-v2.md](docs/MIGRATION-v1-to-v2.md).

## Limitations

**Heavy client-side hydration timing.** Phase A's headless renderer handles most SPAs (`--render auto`). Edge cases that still produce noisy findings: hydration tied to scroll position past the fold, content fetched after user interaction, race-condition-prone third-party widget mounts. For these, manually triggering the `seo-visual` subagent and comparing its Playwright snapshot to the raw-HTML findings is the recommended workflow.

**Local-only without enrichment.** The free tier calls no external API and produces zero-network output. Google API credentials (Tier 0-3) unlock real field data and live indexation status; MCP extensions unlock competitive and AI-citation data but require their respective accounts.

**EU consent scan is static.** `/seo eu` reads fetched HTML; it cannot prove runtime consent gating without a headless interaction pass. Verify CRITICAL consent findings in DevTools or re-run with `--render`.

## Requirements

- Python 3.10+
- Claude Code CLI
- Optional: Playwright Chromium (auto-installed by `install.sh`) for SPA rendering and screenshots
- Optional: Google API credentials for enriched CWV / GSC / GA4 data (see `/seo google setup`)

## Uninstall

```bash
git clone --depth 1 https://github.com/Shieldxx/claude-seo.git
bash claude-seo/uninstall.sh
```

## Extensions

Optional MCP servers add live data to the audit pipeline. The plugin core works without any of them: DataForSEO, Firecrawl, Banana (AI image generation), Ahrefs, SE Ranking, Profound, Bing Webmaster, and Unlighthouse. Setup walkthroughs: [docs/MCP-INTEGRATION.md](docs/MCP-INTEGRATION.md).

```bash
./extensions/dataforseo/install.sh   # requires DataForSEO account
/seo dataforseo serp best coffee shops
```

## Ecosystem

Stashpeak SEO is a fork of [`AgriciDaniel/claude-seo`](https://github.com/AgriciDaniel/claude-seo) (MIT) and interoperates with the upstream Claude Code skill ecosystem:

| Project | What it does | How it connects |
|-------|-------------|-----------------|
| [FLOW](https://github.com/AgriciDaniel/flow) | Evidence-led SEO framework (41 AI prompts, CC BY 4.0) | Knowledge base. Powers the `seo-flow` prompts (attribution preserved). |
| [Claude Banana](https://github.com/AgriciDaniel/banana-claude) | AI image generation via Gemini | Bundled as the `seo-image-gen` extension. |
| [Claude Blog](https://github.com/AgriciDaniel/claude-blog) | Blog writing, optimization, scoring | Companion. Writes content optimized by SEO findings. |

## Documentation

- [Commands Reference](docs/COMMANDS.md)
- [Architecture](docs/ARCHITECTURE.md): 3-layer design, auto-discovery, parallel dispatch
- [Migration v1 → v2](docs/MIGRATION-v1-to-v2.md)
- [MCP Integration](docs/MCP-INTEGRATION.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Contributors](CONTRIBUTORS.md)

## FAQ

### What is Stashpeak SEO?

Stashpeak SEO is an open-source SEO analysis plugin for Claude Code, maintained by Stashpeak and forked from `AgriciDaniel/claude-seo` (MIT). It runs 26 sub-skills and 19 specialist agents in parallel across technical SEO, content quality, Schema.org markup, AI search optimization, local SEO, e-commerce, international SEO, and EU/Czech compliance. Audits produce a prioritized action plan where each recommendation carries the first-principle observation it rests on, its dependency relationship, a "how would we know this failed?" check, and a leading indicator. MIT-licensed, zero proprietary tracking, works fully offline if you skip the optional Google API and MCP-extension enrichments.

### How is Stashpeak SEO different from Screaming Frog or Ahrefs Site Audit?

Different surface area. **Screaming Frog** crawls deeper and faster at the link-graph level. **Ahrefs Site Audit** brings a proprietary backlink index; Stashpeak SEO integrates with Ahrefs via its MCP extension rather than competing. Where Stashpeak SEO leads: conversational LLM-native workflow, recommendation falsifiability, open-source MIT licensing with zero per-domain pricing, AI-search optimization aligned with Google's primary-source guidance, EU/Czech compliance auditing, and primary-source schema-deprecation tracking.

### Does Stashpeak SEO work on single-page applications (Next.js, React, Vue)?

Yes. Phase A of v2 shipped a shared headless renderer (`scripts/render_page.py`) backed by Playwright Chromium. Every fetching subagent supports `--render auto` (the default), which auto-detects SPA hallmarks and switches to a rendered fetch. Set `--render always` to force rendering, or `--render never` for raw HTML only.

### What Google APIs does Stashpeak SEO use, and are they required?

None are required. Stashpeak SEO is fully functional with zero API keys. A 4-tier credential system lets you upgrade gradually from Tier 0 (API key: PageSpeed, CrUX, CrUX History) through Tier 3 (Ads token: Keyword Planner). All credentials live under `~/.config/claude-seo/` with `0o600` permissions; nothing is checked into the repo.

### Is Stashpeak SEO free?

Yes. MIT licensed, fully open source, no per-domain pricing, no telemetry. The core plugin and all 26 sub-skills work without any paid service. Some optional MCP extensions wrap paid services (DataForSEO, Ahrefs, Profound, SE Ranking) where you bring your own account. Google APIs are free from Google with normal account quota and require your own credentials.

## Community Contributors

Stashpeak SEO inherits contributions from the upstream [Pro Hub Challenge](https://github.com/AgriciDaniel/claude-seo):

| Contributor | Contribution |
|------------|-------------|
| **Lutfiya Miller** | Semantic Cluster Engine → `seo-cluster` |
| **Florian Schmitz** | SXO Skill → `seo-sxo` |
| **Dan Colta** | SEO Drift Monitor → `seo-drift` |
| **Chris Muller** | Multi-lingual SEO → `seo-hreflang` enhancements |
| **Matej Marjanovic** | E-commerce + DataForSEO Cost Config → `seo-ecommerce` |
| **puneetindersingh** | Content briefs → `seo-content-brief` |

See [CONTRIBUTORS.md](CONTRIBUTORS.md) for full details. The original project is by [Agrici Daniel](https://github.com/AgriciDaniel).

## License

MIT License. Copyright (c) 2026 agricidaniel; modifications copyright (c) 2026 Stashpeak (David Kohout). See [LICENSE](LICENSE) for details.

## Contributing

Contributions welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting PRs. The project enforces a per-PR audit gate covering manifest consistency, the test suite (271 passing), and a security review before any merge to `main`.

---

## Maintainer

Maintained by **[Stashpeak](https://github.com/Stashpeak)** (David Kohout / Shieldxx). Forked from the open-source [claude-seo](https://github.com/AgriciDaniel/claude-seo) by Agrici Daniel under the MIT license, with EU/Czech compliance, Windows portability, and Stashpeak branding added.
