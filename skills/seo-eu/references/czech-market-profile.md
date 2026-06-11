# Czech Market SEO Profile

Load this for `/seo eu cz`. Covers what is specific to the Czech search market and
not handled by the generic skills. Cultural tone, hreflang `cs-CZ`, and locale
formats live in `seo-hreflang` (`references/cultural-profiles.md`,
`references/locale-formats.md` — Czech rows added there).

## Search landscape

Google dominates CZ, but **Seznam.cz** holds a meaningful minority share and runs
its own crawler, ads, and verticals. Optimizing for CZ means not breaking Seznam.

| Property | What to check |
|----------|---------------|
| **SeznamBot** | `robots.txt` must NOT `Disallow` `SeznamBot`. Confirm crawl access. UA: `Mozilla/5.0 (compatible; SeznamBot/4.0; +http://napoveda.seznam.cz/seznambot-intro/)` |
| **Sklik** | Seznam's ad/retargeting network (`c.seznam.cz`, `sklik`). If present, treat as an advertising tracker for consent purposes (see `gdpr-consent.md`). |
| **Firmy.cz** | Seznam's business directory — the key CZ local citation (Google Business Profile equivalent for Seznam). |
| **Zbozi.cz** | Seznam's shopping comparison engine. CZ e-shops should provide a Zbozi XML feed. |
| **Heureka.cz** | Dominant CZ/SK shopping comparison + reviews ("Ověřeno zákazníky" trust badge). Heureka XML feed + review program. |
| **Mapy.cz** | Seznam maps — secondary local presence to Google Maps. |

## E-commerce feeds (CZ)

For Czech online stores, beyond Google Merchant:
- **Heureka feed** (`heureka.xml`): `ITEM` elements with `PRODUCTNAME`, `PRICE_VAT`,
  `DELIVERY_DATE`, `CATEGORYTEXT`, `EAN`, `PARAM`. Review program adds trust.
- **Zbozi.cz feed** (`zbozi.xml`): Seznam's product feed format.
- Both expect prices **incl. VAT** (`PRICE_VAT`) and CZK.

## cs-CZ formatting (audit on-page)

| Element | Czech convention | Wrong (flag) |
|---------|------------------|--------------|
| Number | `1 234,56` (space thousands, comma decimal) | `1,234.56` |
| Currency | `1 234 Kč` (symbol after, space) or `1 234,- Kč` | `Kč1234`, `$` |
| Date | `1. 1. 2026` or `01.01.2026` (DD.MM.RRRR) | `01/01/2026`, `2026-01-01` in prose |
| Phone | `+420 123 456 789` | local-only without `+420` |
| Decimal Kč | round amounts often `,-` suffix | mixing `.`/`,` |

Detailed locale tables: `seo-hreflang/references/locale-formats.md` (cs-CZ row).

## Czech citations + trust signals

| Source | Why |
|--------|-----|
| Firmy.cz | Primary CZ business directory (Seznam) |
| Najisto.cz | Secondary directory |
| Google Business Profile | Still primary for Google local |
| Heureka "Ověřeno zákazníky" | Strong CZ e-commerce trust badge |
| Zboží.cz "Ověřený obchod" | Seznam trust badge |
| ČOI registration | Czech Trade Inspection — relevant for consumer-facing legitimacy |

NAP consistency across these is handled by `seo-local`; this profile just lists the
CZ-relevant sources to feed into it.

## Czech legal / identity quick map

- Business identity: **IČO** (registration), **DIČ** (`CZ`+IČO if VAT payer). Schema
  patterns in `business-identity-schema.md`; usually shown in footer + obchodní podmínky.
- Mandatory pages: Zásady ochrany osobních údajů, Zásady cookies, (e-shop) Obchodní
  podmínky + Odstoupení od smlouvy (14 dní). See `eu-legal-pages.md`.
- Consent: ePrivacy applies; ÚOOÚ is the Czech DPA. See `gdpr-consent.md`.

## Czech machine-translation pitfalls (for `seo-hreflang` delegation)

Czech is highly inflected — naive MT often produces wrong case/gender agreement and
leaves proper nouns untranslated. Flag pages that look auto-translated into Czech
(identical structure to source, untranslated UI chrome) and delegate the MT-quality
check to `seo-hreflang` (`references/machine-translation-qa.md`). Czech text is
typically a few percent **shorter** than English (Slavic compression), unlike German.

## Severity mapping

| Finding | Severity |
|---------|----------|
| `robots.txt` disallows SeznamBot | CRITICAL |
| CZ e-shop, no Heureka/Zbozi feed | INFO |
| cs-CZ number/date/currency format wrong | INFO |
| Missing IČO/DIČ identity (see business-identity-schema) | WARNING |
| No Firmy.cz / CZ citation presence | INFO |
