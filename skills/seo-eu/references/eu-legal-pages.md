# EU Mandatory Legal Pages Reference

Load this when auditing whether an EU-targeted site exposes the legally required
informational pages and whether they exist across all language versions.

## Always-expected pages (EU-wide)

| Page | Purpose | Common URL slugs |
|------|---------|------------------|
| Privacy policy | GDPR Art. 13/14 transparency | `/privacy`, `/privacy-policy`, `/gdpr`, CZ `/zasady-ochrany-osobnich-udaju`, `/ochrana-osobnich-udaju` |
| Cookie policy | ePrivacy + cookie inventory | `/cookies`, `/cookie-policy`, CZ `/cookies`, `/zasady-cookies` |
| Terms / conditions | Contract terms | `/terms`, `/tos`, CZ `/obchodni-podminky`, `/vop` |

## Country-specific mandatory page

Some jurisdictions legally require a specific imprint/legal-notice page with
operator identity. Flag if missing for the targeted country:

| Country | Mandatory page | Slug hints | Notes |
|---------|----------------|-----------|-------|
| DE / AT | Impressum | `/impressum` | TMG / ECG; operator name, address, contact, register no., VAT |
| CH | Impressum | `/impressum` | recommended; identity + contact |
| FR | Mentions legales | `/mentions-legales` | LCEN; editor, host, SIREN |
| ES | Aviso legal | `/aviso-legal` | LSSI-CE; identity, NIF |
| IT | Note legali | `/note-legali` | identity + P.IVA |
| CZ | Zasady ochrany osobnich udaju + (e-shop) obchodni podminky | `/ochrana-osobnich-udaju`, `/obchodni-podminky` | CZ has no single "Impressum"; identity (IČO/DIČ) typically in footer + OP |
| EU e-commerce | Withdrawal / returns | `/vraceni-zbozi`, `/odstoupeni-od-smlouvy`, `/returns` | 14-day right of withdrawal (Consumer Rights Directive) |

## How to detect

1. Parse footer links from fetched HTML (`parse_html.py` -> `links.internal`).
2. Match hrefs + anchor text against the slug hints and localized labels
   (case-insensitive, accent-insensitive): "privacy", "cookies", "terms",
   "impressum", "mentions legales", "ochrana osobnich udaju", "obchodni podminky".
3. For each detected page, optionally fetch it to confirm it is not a 404 / empty.

## Cross-language parity check

For multi-language EU sites, a legal page present in one locale but missing in
another is a finding. Pair this with `seo-hreflang` content-parity:
- Enumerate language versions (from hreflang).
- For each required legal page, verify it exists per locale.
- Flag locale gaps (e.g., `/privacy` exists for `en` but `/ochrana-osobnich-udaju`
  is missing for `cs`).

## Severity mapping

| Finding | Severity |
|---------|----------|
| No privacy policy link found | WARNING |
| No cookie policy AND trackers detected | CRITICAL (pairs with `gdpr-consent.md`) |
| Country mandatory page missing for targeted market (e.g. Impressum on DE site) | WARNING |
| E-commerce site, no withdrawal/returns page | WARNING |
| Legal page exists in some locales but not others | WARNING |
| Operator identity (name/address) absent from footer AND legal pages | WARNING |

## Notes

- This is a *presence + parity* check, not a legal-content review. Do not opine on
  whether the text of a policy is legally sufficient; recommend legal review.
- Business identity fields (IČO/DIČ/VAT) are audited separately in
  `business-identity-schema.md`.
