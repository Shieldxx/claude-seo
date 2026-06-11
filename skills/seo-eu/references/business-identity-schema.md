# Business Identity Schema Reference (EU / CZ)

Load this when auditing or generating `Organization` / `LocalBusiness` JSON-LD for
EU businesses. Legal identity (registration + tax/VAT numbers) is a trust + E-E-A-T
signal, often legally required to display, and helps disambiguate the entity for
Google's Knowledge Graph.

## Schema.org fields to use

| Field | Meaning | EU/CZ mapping |
|-------|---------|---------------|
| `legalName` | Registered legal name | Full company name incl. legal form (s.r.o., a.s., GmbH, SARL) |
| `name` | Display/brand name | Brand as shown to users |
| `identifier` | Generic registration id | CZ **IČO** (8-digit), DE Handelsregister no., FR SIREN |
| `taxID` | National tax id | CZ **DIČ** (e.g. `CZ12345678`), national tax number |
| `vatID` | EU VAT number | VIES-format VAT id (e.g. `CZ12345678`, `DE123456789`) |
| `address` | PostalAddress | Use `streetAddress`, `postalCode`, `addressLocality`, `addressCountry` |
| `email`, `telephone`, `url` | Contact | E.164 phone (`+420...`) |

Note: in CZ a VAT payer's DIČ and vatID are usually the same `CZ`+IČO string; a
non-VAT-registered subject has an IČO but no `vatID`.

## CZ example (s.r.o., VAT-registered)

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Příklad",
  "legalName": "Příklad s.r.o.",
  "url": "https://priklad.cz",
  "identifier": { "@type": "PropertyValue", "propertyID": "ICO", "value": "12345678" },
  "taxID": "CZ12345678",
  "vatID": "CZ12345678",
  "email": "info@priklad.cz",
  "telephone": "+420123456789",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Václavské náměstí 1",
    "postalCode": "110 00",
    "addressLocality": "Praha",
    "addressCountry": "CZ"
  }
}
```

`propertyID: "ICO"` makes the Czech business id explicit; some implementations also
add a second `identifier` PropertyValue with `propertyID: "DIC"`.

## DE example (GmbH)

```json
{
  "@type": "Organization",
  "legalName": "Beispiel GmbH",
  "identifier": { "@type": "PropertyValue", "propertyID": "HRB", "value": "123456" },
  "vatID": "DE123456789",
  "address": { "@type": "PostalAddress", "addressCountry": "DE" }
}
```

## FR example (SARL/SAS)

```json
{
  "@type": "Organization",
  "legalName": "Exemple SAS",
  "identifier": { "@type": "PropertyValue", "propertyID": "SIREN", "value": "123456789" },
  "vatID": "FR12345678901"
}
```

## EU VAT number formats (for `vatID` sanity check)

| Country | Pattern | Example |
|---------|---------|---------|
| CZ | `CZ` + 8-10 digits | CZ12345678 |
| SK | `SK` + 10 digits | SK1234567890 |
| DE | `DE` + 9 digits | DE123456789 |
| AT | `ATU` + 8 chars | ATU12345678 |
| FR | `FR` + 2 chars + 9 digits | FR12345678901 |
| PL | `PL` + 10 digits | PL1234567890 |

Validate format only; live existence can be checked against the EU **VIES**
service (https://ec.europa.eu/taxation_customs/vies/) — out of scope for static audit.

## Where it should appear

- On the homepage and/or a global `Organization` block (sitewide JSON-LD).
- For `LocalBusiness` (single location), put identity on the LocalBusiness node.
- Mirror the displayed footer identity (the schema should match visible text).

## Severity mapping

| Finding | Severity |
|---------|----------|
| EU business, no `Organization`/`LocalBusiness` schema at all | WARNING |
| Schema present but no `legalName` | INFO |
| EU business, no `vatID`/`taxID`/`identifier` anywhere | WARNING |
| `vatID` present but malformed for its country | INFO |
| Schema identity contradicts visible footer identity | WARNING |

Delegate full LocalBusiness subtype + product schema validation to `seo-local`
(`references/local-schema-types.md`) and `seo-ecommerce`.
