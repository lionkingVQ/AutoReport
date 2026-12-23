#!/usr/bin/env python3
"""
iTunes Search/Lookup API wrapper.
Fetch app metadata from Apple App Store without authentication.

Usage:
    python fetch_itunes.py search "mazii" --country JP --limit 10
    python fetch_itunes.py lookup 899656612 --country JP
    python fetch_itunes.py lookup 899656612 --countries JP,VN,TW,US
"""

import argparse
import json
import sys
import time
import urllib.request
import urllib.parse
import urllib.error


BASE_URL = "https://itunes.apple.com"
MAX_RETRIES = 3
RETRY_DELAY = 3  # seconds
RATE_LIMIT_DELAY = 3  # seconds between requests (stay under 20/min)


def fetch_url(url):
    """Fetch URL with retry logic for rate limiting."""
    for attempt in range(MAX_RETRIES):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ASO-Specialist/1.0"})
            with urllib.request.urlopen(req, timeout=30) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 403 or e.code == 429:
                wait = RETRY_DELAY * (attempt + 1)
                print(f"Rate limited (HTTP {e.code}). Retrying in {wait}s...", file=sys.stderr)
                time.sleep(wait)
            else:
                raise
        except urllib.error.URLError as e:
            if attempt < MAX_RETRIES - 1:
                print(f"Connection error: {e}. Retrying...", file=sys.stderr)
                time.sleep(RETRY_DELAY)
            else:
                raise
    return None


def search_apps(term, country="US", media="software", entity="software", limit=25):
    """Search apps by keyword."""
    params = urllib.parse.urlencode({
        "term": term,
        "country": country,
        "media": media,
        "entity": entity,
        "limit": min(limit, 200),
    })
    url = f"{BASE_URL}/search?{params}"
    data = fetch_url(url)
    if data:
        return data.get("results", [])
    return []


def lookup_app(app_id, country="US"):
    """Get app details by iTunes ID."""
    params = urllib.parse.urlencode({
        "id": app_id,
        "country": country,
    })
    url = f"{BASE_URL}/lookup?{params}"
    data = fetch_url(url)
    if data and data.get("resultCount", 0) > 0:
        return data["results"][0]
    return None


def lookup_multi_country(app_id, countries):
    """Lookup same app across multiple countries."""
    results = {}
    for country in countries:
        print(f"Fetching {app_id} for {country}...", file=sys.stderr)
        result = lookup_app(app_id, country)
        if result:
            results[country] = result
        time.sleep(RATE_LIMIT_DELAY)
    return results


def extract_aso_fields(app_data, country=""):
    """Extract ASO-relevant fields from iTunes API response."""
    if not app_data:
        return None
    return {
        "country": country,
        "trackId": app_data.get("trackId"),
        "trackName": app_data.get("trackName", ""),
        "trackName_length": len(app_data.get("trackName", "")),
        "sellerName": app_data.get("sellerName", ""),
        "primaryGenreName": app_data.get("primaryGenreName", ""),
        "genres": app_data.get("genres", []),
        "price": app_data.get("price", 0),
        "formattedPrice": app_data.get("formattedPrice", ""),
        "currency": app_data.get("currency", ""),
        "description": app_data.get("description", ""),
        "description_length": len(app_data.get("description", "")),
        "releaseNotes": app_data.get("releaseNotes", ""),
        "releaseNotes_length": len(app_data.get("releaseNotes", "")),
        "version": app_data.get("version", ""),
        "currentVersionReleaseDate": app_data.get("currentVersionReleaseDate", ""),
        "releaseDate": app_data.get("releaseDate", ""),
        "averageUserRating": app_data.get("averageUserRating", 0),
        "userRatingCount": app_data.get("userRatingCount", 0),
        "averageUserRatingForCurrentVersion": app_data.get("averageUserRatingForCurrentVersion", 0),
        "userRatingCountForCurrentVersion": app_data.get("userRatingCountForCurrentVersion", 0),
        "contentAdvisoryRating": app_data.get("contentAdvisoryRating", ""),
        "fileSizeBytes": app_data.get("fileSizeBytes", "0"),
        "fileSizeMB": round(int(app_data.get("fileSizeBytes", "0")) / 1024 / 1024, 1),
        "minimumOsVersion": app_data.get("minimumOsVersion", ""),
        "languageCodesISO2A": app_data.get("languageCodesISO2A", []),
        "screenshotUrls": app_data.get("screenshotUrls", []),
        "screenshotCount": len(app_data.get("screenshotUrls", [])),
        "ipadScreenshotUrls": app_data.get("ipadScreenshotUrls", []),
        "ipadScreenshotCount": len(app_data.get("ipadScreenshotUrls", [])),
        "artworkUrl512": app_data.get("artworkUrl512", ""),
        "artworkUrl100": app_data.get("artworkUrl100", ""),
        "trackViewUrl": app_data.get("trackViewUrl", ""),
        "supportedDevices": len(app_data.get("supportedDevices", [])),
    }


def main():
    parser = argparse.ArgumentParser(description="iTunes Search/Lookup API for ASO")
    subparsers = parser.add_subparsers(dest="command")

    # Search command
    search_parser = subparsers.add_parser("search", help="Search apps by keyword")
    search_parser.add_argument("term", help="Search keyword")
    search_parser.add_argument("--country", default="US", help="Country code (default: US)")
    search_parser.add_argument("--limit", type=int, default=25, help="Max results (default: 25)")
    search_parser.add_argument("--raw", action="store_true", help="Output raw API response")

    # Lookup command
    lookup_parser = subparsers.add_parser("lookup", help="Get app details by ID")
    lookup_parser.add_argument("app_id", help="iTunes app ID")
    lookup_parser.add_argument("--country", default="US", help="Country code (default: US)")
    lookup_parser.add_argument("--countries", help="Comma-separated country codes for multi-lookup")
    lookup_parser.add_argument("--raw", action="store_true", help="Output raw API response")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command == "search":
        results = search_apps(args.term, args.country, limit=args.limit)
        if args.raw:
            print(json.dumps(results, indent=2, ensure_ascii=False))
        else:
            extracted = [extract_aso_fields(r, args.country) for r in results]
            print(json.dumps(extracted, indent=2, ensure_ascii=False))

    elif args.command == "lookup":
        if args.countries:
            countries = [c.strip() for c in args.countries.split(",")]
            results = lookup_multi_country(args.app_id, countries)
            if args.raw:
                print(json.dumps(results, indent=2, ensure_ascii=False))
            else:
                extracted = {c: extract_aso_fields(r, c) for c, r in results.items()}
                print(json.dumps(extracted, indent=2, ensure_ascii=False))
        else:
            result = lookup_app(args.app_id, args.country)
            if args.raw:
                print(json.dumps(result, indent=2, ensure_ascii=False))
            else:
                extracted = extract_aso_fields(result, args.country)
                print(json.dumps(extracted, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
