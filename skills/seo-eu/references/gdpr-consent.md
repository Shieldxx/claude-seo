# GDPR / Cookie Consent Audit Reference

Load this when auditing on-page cookie consent. The companion script
`scripts/eu_consent_check.py` automates the detection described here.

## The ePrivacy rule (why this matters)

Under the ePrivacy Directive ("cookie law") + GDPR, storing or reading
**non-essential** cookies/trackers in the EU requires the user's **prior**,
informed, opt-in consent. Practically: analytics and advertising tags must NOT
fire before the visitor accepts. The most common real-world violation is a site
that loads GA4 / Meta Pixel on page load with no consent gate.

`dma-consent-mode-v2.md` (in `seo-google/references/`) covers the *measurement*
side (GSC/GA4 reporting impact). This file covers the *on-page compliance* side.

## CMP signatures (consent management platforms)

If one of these is present, the site has a consent layer (still verify it gates
trackers, not just shows a banner):

| CMP | Signature (in HTML / script src) |
|-----|----------------------------------|
| Cookiebot | `consent.cookiebot.com`, `Cookiebot` |
| OneTrust | `cdn.cookielaw.org`, `onetrust`, `optanon` |
| Usercentrics | `usercentrics`, `app.usercentrics.eu` |
| Complianz (WP) | `complianz`, `cmplz` |
| CookieYes | `cookieyes`, `cookie-law-info` |
| Didomi | `didomi`, `sdk.privacy-center.org` |
| Klaro | `klaro` |
| Osano | `osano.com` |
| Borlabs (DE) | `borlabs-cookie` |
| CookieFirst | `cookiefirst` |
| Iubenda | `iubenda.com` |
| Termly | `termly.io` |
| Quantcast / Sourcepoint | `quantcast`, `cmp.sp-prod`, `sourcepoint` |
| Seznam consent | `cmp.seznam.cz` |

## Tracker signatures (classified)

**Advertising / marketing (highest risk if pre-consent):**
- Google Ads / DoubleClick: `googleadservices`, `doubleclick.net`, `googlesyndication`
- Meta Pixel: `connect.facebook.net`, `fbq(`
- TikTok: `analytics.tiktok.com`, `ttq.`
- LinkedIn Insight: `snap.licdn.com`, `_linkedin_partner_id`
- Sklik (Seznam ads, CZ): `c.seznam.cz`, `sklik`, `retargeting.js`

**Analytics:**
- GA4 / gtag: `googletagmanager.com/gtag/js`, `G-` measurement id, `gtag(`
- Google Tag Manager: `googletagmanager.com/gtm.js`, `GTM-`
- Universal Analytics (legacy): `google-analytics.com/analytics.js`, `UA-`
- Hotjar: `static.hotjar.com`, `hj(`
- Microsoft Clarity: `clarity.ms`, `clarity(`
- Matomo: `matomo.js`, `_paq` (often self-hosted / consent-exempt if anonymized)

**Essential (generally consent-exempt):** CSRF tokens, load balancer, language,
cart session. Do not flag these.

## Consent Mode v2 detection

Look for, BEFORE any tag fires:
```js
gtag('consent', 'default', {
  ad_storage: 'denied',
  analytics_storage: 'denied',
  ad_user_data: 'denied',
  ad_personalization: 'denied',
  wait_for_update: 500
});
```
Also check for `ads_data_redaction: true`. Presence of a `default` consent state
with `denied` values is the correct EU baseline.

## Severity mapping

| Finding | Severity |
|---------|----------|
| Advertising tracker present, NO CMP, NO Consent Mode default | CRITICAL |
| Analytics tracker present, NO CMP, NO Consent Mode default | CRITICAL |
| Trackers present, CMP present, but NO Consent Mode v2 default | WARNING |
| CMP present + Consent Mode v2 default denied | PASS (note it) |
| Only essential cookies, no trackers | PASS |
| Legacy Universal Analytics (`UA-`) still present | WARNING (GA UA sunset 2023) |

## Static-vs-runtime caveat (state this in every report)

`eu_consent_check.py` reads **fetched HTML only**; it does not execute JavaScript
or click the banner. It can prove a tracker is *referenced* and whether a CMP /
Consent Mode default is *present in markup*. It cannot prove the tracker is
actually blocked until consent at runtime. For SPA sites or JS-injected CMPs,
re-run with `--render` (headless) or verify manually in DevTools (Network tab,
before vs after accepting). Report findings as "likely" not "proven".

## Primary sources

- ePrivacy Directive 2002/58/EC + GDPR Art. 6/7
- EDPB guidelines on consent (03/2022)
- Consent Mode v2: https://support.google.com/google-ads/answer/14411014
- Czech: Zákon č. 127/2005 Sb. (o elektronických komunikacích), ÚOOÚ guidance
