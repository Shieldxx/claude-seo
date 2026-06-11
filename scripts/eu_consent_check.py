#!/usr/bin/env python3
"""
EU cookie-consent / tracker static auditor.

Fetches a page through the project's SSRF-safe pipeline and detects, from the
returned HTML only:
  - Consent Management Platforms (CMPs)
  - Analytics / advertising trackers (classified)
  - Google Consent Mode v2 signals (default consent state, ads_data_redaction)

It then applies the ePrivacy rule (EU non-essential trackers need prior opt-in)
to flag the most common on-page GDPR risk: trackers firing with no consent layer.

LIMITATION: this is a STATIC scan of fetched HTML. It does not execute page
JavaScript or click the banner, so it cannot prove runtime consent gating. For
SPA / JS-injected CMPs, use --render (headless) or verify manually in DevTools.

Usage:
    python eu_consent_check.py <url>
    python eu_consent_check.py <url> --json
    python eu_consent_check.py <url> --render   # SPA-aware headless fetch

Output: JSON with detected CMPs, trackers, consent-mode state, and findings.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from google_auth import validate_url  # noqa: E402

# ---------------------------------------------------------------------------
# Signatures (all matched case-insensitively against the fetched HTML)
# ---------------------------------------------------------------------------

# CMP name -> list of substrings that indicate its presence
CMP_SIGNATURES = {
    "Cookiebot": ["consent.cookiebot.com", "cookiebot"],
    "OneTrust": ["cdn.cookielaw.org", "onetrust", "optanon"],
    "Usercentrics": ["usercentrics", "app.usercentrics.eu"],
    "Complianz": ["complianz", "cmplz"],
    "CookieYes": ["cookieyes", "cookie-law-info"],
    "Didomi": ["didomi", "sdk.privacy-center.org"],
    "Klaro": ["klaro"],
    "Osano": ["osano.com"],
    "Borlabs": ["borlabs-cookie"],
    "CookieFirst": ["cookiefirst"],
    "Iubenda": ["iubenda.com"],
    "Termly": ["termly.io"],
    "Quantcast/Sourcepoint": ["quantcast", "cmp.sp-prod", "sourcepoint"],
    "Seznam CMP": ["cmp.seznam.cz"],
}

# tracker name -> (class, [substrings])
TRACKER_SIGNATURES = {
    "Google Ads / DoubleClick": ("advertising", ["googleadservices", "doubleclick.net", "googlesyndication"]),
    "Meta Pixel": ("advertising", ["connect.facebook.net", "fbq("]),
    "TikTok Pixel": ("advertising", ["analytics.tiktok.com"]),
    "LinkedIn Insight": ("advertising", ["snap.licdn.com", "_linkedin_partner_id"]),
    "Sklik (Seznam)": ("advertising", ["c.seznam.cz", "sklik", "retargeting.js"]),
    "Google Tag Manager": ("analytics", ["googletagmanager.com/gtm.js", "gtm-"]),
    "GA4 (gtag)": ("analytics", ["googletagmanager.com/gtag/js", "gtag("]),
    "Universal Analytics (legacy)": ("analytics", ["google-analytics.com/analytics.js"]),
    "Hotjar": ("analytics", ["static.hotjar.com", "hotjar.com"]),
    "Microsoft Clarity": ("analytics", ["clarity.ms"]),
    "Matomo": ("analytics", ["matomo.js", "/matomo.php"]),
}

# legacy GA UA measurement id, e.g. UA-12345-1
_UA_RE = re.compile(r"\bUA-\d{4,}-\d+\b")
# Consent Mode default state, e.g. gtag('consent', 'default', {...})
_CONSENT_DEFAULT_RE = re.compile(
    r"""gtag\(\s*['"]consent['"]\s*,\s*['"]default['"]""", re.IGNORECASE
)
_ADS_REDACTION_RE = re.compile(r"ads_data_redaction", re.IGNORECASE)


# ---------------------------------------------------------------------------
# Fetch (SSRF-safe, Windows-portable)
# ---------------------------------------------------------------------------

def fetch_html(url: str, render: bool = False) -> dict:
    """Fetch page HTML via fetch_page.py. Returns {html, status_code, error}."""
    result = {"html": None, "status_code": None, "error": None}

    # Force UTF-8 on child stdio so non-Latin-1 page content (Czech, German, etc.)
    # round-trips through the subprocess pipes on Windows (cp1252 default).
    child_env = dict(os.environ)
    child_env["PYTHONIOENCODING"] = "utf-8"

    cmd = [sys.executable, os.path.join(SCRIPTS_DIR, "fetch_page.py"), url]
    if render:
        cmd += ["--render", "auto"]

    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=child_env,
            timeout=90,
        )
    except subprocess.TimeoutExpired:
        result["error"] = "Page fetch timed out"
        return result

    if proc.returncode != 0:
        result["error"] = f"Fetch failed: {(proc.stderr or '').strip() or 'unknown error'}"
        return result

    result["html"] = proc.stdout or ""
    status_match = re.search(r"Status:\s*(\d+)", proc.stderr or "")
    result["status_code"] = int(status_match.group(1)) if status_match else None
    return result


# ---------------------------------------------------------------------------
# Analysis
# ---------------------------------------------------------------------------

def analyze(html: str) -> dict:
    """Detect CMPs, trackers, and consent-mode signals in HTML."""
    low = html.lower()

    cmps = [name for name, subs in CMP_SIGNATURES.items()
            if any(s in low for s in subs)]

    trackers = []
    for name, (klass, subs) in TRACKER_SIGNATURES.items():
        if any(s in low for s in subs):
            trackers.append({"name": name, "class": klass})

    legacy_ua = bool(_UA_RE.search(html))

    consent_mode = {
        "default_present": bool(_CONSENT_DEFAULT_RE.search(html)),
        "ads_data_redaction": bool(_ADS_REDACTION_RE.search(html)),
    }

    return {
        "cmp": cmps,
        "trackers": trackers,
        "legacy_universal_analytics": legacy_ua,
        "consent_mode": consent_mode,
    }


def build_findings(detected: dict) -> list:
    """Apply the ePrivacy rule + supporting checks. Returns findings list."""
    findings = []
    has_cmp = bool(detected["cmp"])
    classes = {t["class"] for t in detected["trackers"]}
    has_adv = "advertising" in classes
    has_ana = "analytics" in classes
    consent_default = detected["consent_mode"]["default_present"]

    if (has_adv or has_ana) and not has_cmp and not consent_default:
        which = "advertising" if has_adv else "analytics"
        findings.append({
            "severity": "CRITICAL",
            "pillar": "consent",
            "message": (
                f"{which.capitalize()} trackers detected with no CMP and no Consent "
                "Mode default. Under ePrivacy, EU non-essential trackers require prior "
                "opt-in. Add a CMP that gates tags + a Consent Mode v2 default state."
            ),
        })
    elif (has_adv or has_ana) and has_cmp and not consent_default:
        findings.append({
            "severity": "WARNING",
            "pillar": "consent",
            "message": (
                "CMP detected but no Google Consent Mode v2 default state found. "
                "Add gtag('consent','default',{...denied}) before tags fire."
            ),
        })

    if detected["legacy_universal_analytics"]:
        findings.append({
            "severity": "WARNING",
            "pillar": "consent",
            "message": "Legacy Universal Analytics (UA-) id present; GA UA stopped "
                       "processing in 2023. Migrate to GA4.",
        })

    if not detected["trackers"]:
        findings.append({
            "severity": "INFO",
            "pillar": "consent",
            "message": "No analytics/advertising trackers detected in HTML (clean, "
                       "or trackers are JS-injected; re-run with --render to confirm).",
        })

    return findings


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def run(url: str, render: bool = False) -> dict:
    if not validate_url(url):
        return {"error": "URL rejected: only public http/https URLs are accepted (SSRF protection)"}

    fetched = fetch_html(url, render=render)
    if fetched["error"]:
        return {"error": fetched["error"]}

    detected = analyze(fetched["html"])
    findings = build_findings(detected)
    summary = {
        "critical": sum(1 for f in findings if f["severity"] == "CRITICAL"),
        "warning": sum(1 for f in findings if f["severity"] == "WARNING"),
        "info": sum(1 for f in findings if f["severity"] == "INFO"),
    }

    return {
        "url": url,
        "status_code": fetched["status_code"],
        "render_used": render,
        "cmp": detected["cmp"],
        "trackers": detected["trackers"],
        "consent_mode": detected["consent_mode"],
        "legacy_universal_analytics": detected["legacy_universal_analytics"],
        "findings": findings,
        "summary": summary,
        "limitation": (
            "Static HTML scan only - does not execute JavaScript or click the banner, "
            "so it cannot prove runtime consent gating. Verify CRITICAL findings in "
            "DevTools (Network, before vs after accepting) or with --render."
        ),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Static EU cookie-consent / tracker auditor"
    )
    parser.add_argument("url", help="URL to audit")
    parser.add_argument("--render", action="store_true",
                        help="SPA-aware headless fetch (delegates to render_page.py)")
    parser.add_argument("--json", "-j", action="store_true",
                        help="Output as JSON (default human-readable summary)")
    args = parser.parse_args()

    result = run(args.url, render=args.render)

    if args.json or result.get("error"):
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        if result.get("error"):
            print(f"Error: {result['error']}")
        else:
            s = result["summary"]
            print(f"EU consent scan: {result['url']} (status {result['status_code']})")
            print(f"  CMP: {', '.join(result['cmp']) or 'none detected'}")
            print(f"  Trackers: {len(result['trackers'])} "
                  f"({', '.join(t['name'] for t in result['trackers']) or 'none'})")
            print(f"  Consent Mode default: {result['consent_mode']['default_present']}")
            print(f"  Findings: {s['critical']} CRITICAL / {s['warning']} WARNING / {s['info']} INFO")
            for f in result["findings"]:
                print(f"    [{f['severity']}] {f['message']}")
            print(f"  Note: {result['limitation']}")

    if result.get("error"):
        sys.exit(1)


if __name__ == "__main__":
    main()
