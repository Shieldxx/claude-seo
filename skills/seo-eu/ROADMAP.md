# seo-eu Roadmap

v1 (shipped) is the **Focused MVP**: cookie consent / CMP audit, mandatory legal
pages, business identity schema (IČO/DIČ/EU VAT), and the Czech market layer
(Seznam, Zboží/Heureka, cs-CZ, Czech citations), plus the `eu_consent_check.py`
scanner. Everything below was deliberately deferred and should land as follow-ups.

## Deferred (agreed scope, not yet built)

### 1. EU e-commerce consumer law
- 14-day right of withdrawal (Consumer Rights Directive) page + visibility audit.
- VAT display rules (price incl. VAT for consumers; per-country thresholds).
- Pre-contractual info, delivery terms, complaint procedure (CZ: reklamační řád).
- Zboží.cz + Heureka XML feed generation/validation (currently profile notes only).
- Likely a new `references/eu-ecommerce-law.md` + delegation to `seo-ecommerce`.

### 2. European Accessibility Act (EAA) / WCAG
- v1 only raises an awareness flag and defers to `seo-technical`.
- Build a real WCAG 2.1 AA checklist (contrast, focus order, alt text, forms,
  keyboard nav) + EAA applicability detection (B2C scope, micro-enterprise carve-out).
- Decide: extend `seo-technical/agent-friendly-pages.md` vs new `references/eaa-wcag.md`.

### 3. Runtime consent verification
- `eu_consent_check.py` is static (HTML only). Add a headless mode that loads the
  page, snapshots network requests before/after clicking "reject all", and proves
  whether trackers actually gate on consent. Reuse `render_page.py` / Playwright.

### 4. More country profiles
- v1 ships a full Czech profile + generic EU. Add SK, PL, DE-depth, etc. as
  `cultural-profiles.md` rows + per-country mandatory-page maps in `eu-legal-pages.md`.

### 5. VIES VAT validation (optional)
- Live VAT-number existence check against the EU VIES service (network call).
  Currently format-only sanity check.

### 6. Deeper legal-page content review
- v1 checks presence + cross-language parity only. A future pass could heuristically
  check a privacy policy actually names a controller, legal basis, retention, and
  data-subject rights (still recommend human legal review).

## Notes
- Keep reuse-first: extend `seo-hreflang` / `seo-local` / `seo-ecommerce` /
  `seo-technical` rather than duplicating their logic here.
- Any new reference file must be linked from `SKILL.md` (repo CI guards orphan refs).
- A version bump (for a clean published update) cascades to every skill's
  `metadata.version` — do it as its own change, not bundled with a feature.
