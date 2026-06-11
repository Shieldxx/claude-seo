---
name: seo-eu
description: >
  EU and Czech SEO compliance plus market optimization. Audits GDPR / cookie consent
  (CMP detection, trackers firing before consent, Consent Mode v2), mandatory legal
  pages (privacy policy, cookie policy, terms, Impressum / Mentions legales), business
  identity in schema (ICO / DIC / EU VAT), and the Czech search market (Seznam.cz,
  Zbozi.cz / Heureka, cs-CZ formats, Czech citations). Use when user says "GDPR",
  "cookie consent", "cookie banner", "Consent Mode", "EU SEO", "Czech SEO", "Seznam",
  "Zbozi", "Heureka", "ICO", "DIC", "VAT number", "Impressum", "ePrivacy", "EAA", or
  "EU compliance".
user-invokable: true
argument-hint: "[cz] <url>"
license: MIT
metadata:
  author: David Kohout (Shieldxx)
  version: "2.0.1"
  category: seo
---

# SEO EU: EU & Czech Compliance + Market Optimization

EU regulatory compliance and Czech-market SEO in one skill. Fills the gaps the core
skills do not cover: on-page cookie-consent / CMP auditing, mandatory legal pages,
legal business identity in schema (ICO / DIC / EU VAT), and the Czech search
landscape (Seznam.cz, Zbozi.cz / Heureka, cs-CZ formatting, Czech citations).

This skill **reuses** existing skills instead of duplicating them: hreflang and
cultural fit -> `seo-hreflang`, NAP / citations -> `seo-local`, GA4 / GSC DMA
impact -> `seo-google` (`references/dma-consent-mode-v2.md`), product schema ->
`seo-ecommerce`.

---

## Commands

| Command | What it does |
|---------|-------------|
| `/seo eu <url>` | EU compliance audit: cookie consent / CMP, legal pages, business identity schema, accessibility flag |
| `/seo eu cz <url>` | EU compliance audit **plus** the Czech-market layer (Seznam, Zbozi/Heureka, cs-CZ, Czech citations) |

`<url>` is required. Without it, ask for the target URL.

---

## What It Audits

### 1. Cookie consent / GDPR (pillar A)
- **CMP detection** — is a consent management platform present (Cookiebot, OneTrust,
  Usercentrics, Complianz, CookieYes, Didomi, Klaro, Borlabs, CookieFirst, ...)?
- **Pre-consent trackers** — are analytics / advertising scripts (GA4, GTM, Meta
  Pixel, Hotjar, Clarity, Sklik) present with **no** CMP and **no** Consent Mode
  default? Under the ePrivacy Directive, EU non-essential cookies require **prior**
  opt-in. This is the single biggest EU on-page risk.
- **Consent Mode v2** — is `gtag('consent', 'default', ...)` set before tags fire,
  with `ad_storage` / `analytics_storage` / `ads_data_redaction`?
- Load `references/gdpr-consent.md` for signatures, severity model, and the static
  vs runtime detection caveat.

### 2. Mandatory legal pages (pillar A)
- Privacy policy, cookie policy, terms (and the country-specific mandatory page:
  Impressum in DE/AT, Mentions legales in FR, Aviso legal in ES, Zasady ochrany
  osobnich udaju in CZ).
- Footer link presence + cross-language parity (legal page in one locale but not
  another). Load `references/eu-legal-pages.md`.

### 3. Business identity in schema (pillar A)
- `Organization` / `LocalBusiness` carrying `legalName`, `taxID`, `vatID`,
  `identifier` (ICO / DIC / EU VAT). Missing legal identity weakens trust + E-E-A-T
  and is often legally required to display. Load `references/business-identity-schema.md`
  for JSON-LD patterns per EU jurisdiction (CZ first).

### 4. Accessibility (pillar A — flag only in v1)
- European Accessibility Act (EAA) is in force since 2025-06-28 for many B2C sites.
  v1 raises an **awareness flag** and defers to `seo-technical`
  (`references/agent-friendly-pages.md`). Full WCAG 2.1 AA audit is on the roadmap.

### 5. Czech market (pillar B — `/seo eu cz` only)
- **Seznam.cz** — second engine in CZ. Check `robots.txt` does not block `SeznamBot`;
  note `cs` language signals.
- **Zbozi.cz / Heureka.cz** — Czech shopping comparison feeds for e-commerce.
- **cs-CZ formatting** — `1 234,56` (narrow no-break space + comma), `DD.MM.RRRR`,
  `1 234 Kc` (symbol after, space), `+420 XXX XXX XXX`.
- **Czech citations + trust** — Firmy.cz, Najisto, ČOI registration where relevant.
- Load `references/czech-market-profile.md`. Cultural tone + hreflang cs-CZ are in
  `seo-hreflang` (`references/cultural-profiles.md`, `references/locale-formats.md`).

---

## Workflow

1. **Validate URL** (SSRF protection — all fetching via `scripts/fetch_page.py`).
2. **Run the consent scanner**: `python scripts/eu_consent_check.py <url> --json`.
   It fetches the page through the validated pipeline and reports detected CMPs,
   trackers (classified analytics / advertising / other), and Consent Mode signals.
3. **Fetch + parse** the page (`scripts/fetch_page.py` -> `scripts/parse_html.py`)
   for legal-page links (footer hrefs) and JSON-LD business identity.
4. **Evaluate** against the four pillars (and the Czech layer if `cz`).
5. **For full coverage, delegate**: hreflang -> `/seo hreflang`, NAP -> `/seo local`,
   GA4/GSC DMA impact -> `/seo google`, product schema -> `/seo ecommerce`.
6. **Emit findings** by severity with concrete fixes (see Output Format).

For audits, the orchestrator may spawn the `seo-eu` subagent in parallel (it is
spawned automatically during `/seo audit` when EU/Czech signals are detected — see
`skills/seo/SKILL.md`).

---

## Severity Model

| Level | Meaning | Examples |
|-------|---------|----------|
| **CRITICAL** | Legal exposure or indexing block | Advertising trackers firing with no CMP and no Consent Mode default; SeznamBot disallowed in robots.txt |
| **WARNING** | Likely non-compliance / weak signal | CMP present but no Consent Mode v2; missing privacy or cookie policy; missing `vatID`/`taxID` on an EU business |
| **INFO** | Awareness / opportunity | cs-CZ number/date format mismatch; no Zbozi/Heureka feed on a CZ e-shop; EAA awareness flag |

---

## Output Format

1. **Compliance summary line**: counts of CRITICAL / WARNING / INFO.
2. **Findings table**: pillar, severity, evidence (what was/wasn't detected), fix.
3. **Detected stack**: CMP (or "none"), trackers by class, Consent Mode status.
4. **Delegations**: which sibling skills to run for the parts this skill defers.
5. Honest **limitation note**: the consent scan is a *static* heuristic on fetched
   HTML — it cannot prove runtime consent gating without a headless interaction pass.

---

## Reference Files

Load on-demand (never all at startup):
- `references/gdpr-consent.md` — CMP + tracker signatures, Consent Mode v2, ePrivacy,
  static-vs-runtime caveat
- `references/eu-legal-pages.md` — mandatory pages per country, footer + parity checks
- `references/business-identity-schema.md` — `legalName` / `taxID` / `vatID` JSON-LD
  per EU jurisdiction (CZ first)
- `references/czech-market-profile.md` — Seznam, Zbozi/Heureka, cs-CZ formats, Czech
  citations, ČOI

Roadmap for deferred scope (EU e-commerce consumer law, full EAA/WCAG, more country
profiles): `ROADMAP.md`.

---

## Cross-Skill Delegation

| Need | Delegate to |
|------|-------------|
| hreflang validation, cs-CZ cultural fit, content parity | `/seo hreflang <url>` |
| NAP consistency, Czech local citations, GBP | `/seo local <url>` |
| GA4 / GSC reporting impact of DMA + Consent Mode v2 | `/seo google <url>` |
| Product schema, Zbozi/Heureka feed depth | `/seo ecommerce <url>` |
| WCAG / agent-friendly accessibility | `/seo technical <url>` |

---

## Error Handling

| Scenario | Action |
|----------|--------|
| URL unreachable | Report error from `fetch_page.py`. Do not guess. |
| SSRF blocked (private IP) | Report rejection. Never bypass. |
| `eu_consent_check.py` finds no scripts | Report "no trackers detected" (a clean result), not an error. |
| JS-injected CMP not in raw HTML | Note the static-scan limitation; suggest re-running with `--render` (headless) for SPA sites. |
| Non-EU / non-CZ site | Note the site shows no EU/CZ targeting signals; ask whether to proceed anyway. |

---

## Security

- All page fetching goes through `scripts/fetch_page.py` (SSRF-safe: blocks private
  IPs, loopback, reserved ranges, GCP metadata).
- No curl, no raw HTTP, no `verify=False`.
- The consent scanner reads fetched HTML only; it does not execute page JavaScript.
