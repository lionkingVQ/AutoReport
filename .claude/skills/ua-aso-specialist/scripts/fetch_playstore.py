#!/usr/bin/env python3
"""
Google Play Store scraper wrapper using google-play-scraper library.
Fetch app metadata, reviews, similar apps, and search suggestions.

Requires: pip install google-play-scraper

Usage:
    python fetch_playstore.py app com.mazii.dictionary --lang vi --country vn
    python fetch_playstore.py search "japanese dictionary" --lang vi --country vn
    python fetch_playstore.py reviews com.mazii.dictionary --lang vi --count 100
    python fetch_playstore.py similar com.mazii.dictionary
    python fetch_playstore.py suggest "learn japanese" --country vn
"""

import argparse
import json
import sys
import time

try:
    from google_play_scraper import app, search, reviews, Sort
    HAS_SCRAPER = True
except ImportError:
    HAS_SCRAPER = False


MAX_RETRIES = 3
RETRY_DELAY = 5


def check_dependency():
    if not HAS_SCRAPER:
        print("Error: google-play-scraper not installed.", file=sys.stderr)
        print("Install with: pip install google-play-scraper", file=sys.stderr)
        sys.exit(1)


def retry_on_error(func, *args, **kwargs):
    """Retry function on error with exponential backoff."""
    for attempt in range(MAX_RETRIES):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            if attempt < MAX_RETRIES - 1:
                wait = RETRY_DELAY * (attempt + 1)
                print(f"Error: {e}. Retrying in {wait}s...", file=sys.stderr)
                time.sleep(wait)
            else:
                print(f"Failed after {MAX_RETRIES} attempts: {e}", file=sys.stderr)
                return None


def fetch_app(app_id, lang="en", country="us"):
    """Get full app details."""
    result = retry_on_error(app, app_id, lang=lang, country=country)
    if result:
        return extract_aso_fields(result, country)
    return None


def fetch_app_multi_country(app_id, lang, countries):
    """Fetch same app across multiple countries."""
    results = {}
    for country in countries:
        print(f"Fetching {app_id} for {country}...", file=sys.stderr)
        result = fetch_app(app_id, lang=lang, country=country)
        if result:
            results[country] = result
        time.sleep(2)
    return results


def fetch_search(term, lang="en", country="us", n_hits=30):
    """Search apps by keyword."""
    result = retry_on_error(search, term, lang=lang, country=country, n_hits=n_hits)
    if result:
        return [extract_search_result(r, country) for r in result]
    return []


def fetch_reviews(app_id, lang="en", country="us", count=100, sort_by="newest"):
    """Fetch app reviews."""
    sort_map = {
        "newest": Sort.NEWEST,
        "most_relevant": Sort.MOST_RELEVANT,
    }
    sort = sort_map.get(sort_by, Sort.NEWEST)

    result, _ = retry_on_error(
        reviews, app_id, lang=lang, country=country, count=count, sort=sort
    ) or ([], None)

    return [extract_review(r) for r in result] if result else []


def fetch_suggest(term, country="us"):
    """Get search suggestions (autocomplete)."""
    try:
        from google_play_scraper import suggest as gp_suggest
        result = retry_on_error(gp_suggest, term, country=country)
        return result if result else []
    except ImportError:
        # suggest may not be available in all versions
        print("suggest() not available in this version of google-play-scraper", file=sys.stderr)
        return []


def extract_aso_fields(app_data, country=""):
    """Extract ASO-relevant fields from Play Store data."""
    if not app_data:
        return None
    return {
        "country": country,
        "appId": app_data.get("appId", ""),
        "title": app_data.get("title", ""),
        "title_length": len(app_data.get("title", "")),
        "summary": app_data.get("summary", ""),  # short description
        "summary_length": len(app_data.get("summary", "")),
        "description": app_data.get("description", ""),
        "description_length": len(app_data.get("description", "")),
        "descriptionHTML": app_data.get("descriptionHTML", "")[:200] + "..." if app_data.get("descriptionHTML") else "",
        "developer": app_data.get("developer", ""),
        "developerId": app_data.get("developerId", ""),
        "genre": app_data.get("genre", ""),
        "genreId": app_data.get("genreId", ""),
        "categories": app_data.get("categories", []),
        "price": app_data.get("price", 0),
        "free": app_data.get("free", True),
        "currency": app_data.get("currency", ""),
        "offersIAP": app_data.get("offersIAP", False),
        "inAppProductPrice": app_data.get("inAppProductPrice", ""),
        "score": app_data.get("score", 0),
        "ratings": app_data.get("ratings", 0),
        "reviews": app_data.get("reviews", 0),
        "histogram": app_data.get("histogram", []),  # [1star, 2star, 3star, 4star, 5star]
        "installs": app_data.get("installs", ""),
        "minInstalls": app_data.get("minInstalls", 0),
        "realInstalls": app_data.get("realInstalls", 0),
        "version": app_data.get("version", ""),
        "androidVersion": app_data.get("androidVersion", ""),
        "androidVersionText": app_data.get("androidVersionText", ""),
        "released": app_data.get("released", ""),
        "updated": app_data.get("updated", 0),  # timestamp
        "lastUpdatedOn": app_data.get("lastUpdatedOn", ""),
        "contentRating": app_data.get("contentRating", ""),
        "contentRatingDescription": app_data.get("contentRatingDescription", ""),
        "adSupported": app_data.get("adSupported", False),
        "containsAds": app_data.get("containsAds", False),
        "privacyPolicy": app_data.get("privacyPolicy", ""),
        "size": app_data.get("size", ""),
        "icon": app_data.get("icon", ""),
        "headerImage": app_data.get("headerImage", ""),  # feature graphic
        "screenshots": app_data.get("screenshots", []),
        "screenshotCount": len(app_data.get("screenshots", [])),
        "video": app_data.get("video", ""),
        "videoImage": app_data.get("videoImage", ""),
        "url": app_data.get("url", ""),
        "recentChanges": app_data.get("recentChanges", ""),  # What's New
        "recentChanges_length": len(app_data.get("recentChanges", "")),
        "similarApps": [s for s in (app_data.get("similarApps", []) or [])][:10],
    }


def extract_search_result(result, country=""):
    """Extract key fields from search result."""
    if not result:
        return None
    return {
        "country": country,
        "appId": result.get("appId", ""),
        "title": result.get("title", ""),
        "developer": result.get("developer", ""),
        "score": result.get("score", 0),
        "price": result.get("price", 0),
        "free": result.get("free", True),
        "icon": result.get("icon", ""),
        "installs": result.get("installs", ""),
    }


def extract_review(review):
    """Extract key fields from review."""
    if not review:
        return None
    return {
        "reviewId": review.get("reviewId", ""),
        "userName": review.get("userName", ""),
        "score": review.get("score", 0),
        "content": review.get("content", ""),
        "thumbsUpCount": review.get("thumbsUpCount", 0),
        "at": str(review.get("at", "")),
        "replyContent": review.get("replyContent", ""),
        "repliedAt": str(review.get("repliedAt", "")) if review.get("repliedAt") else None,
    }


def main():
    check_dependency()

    parser = argparse.ArgumentParser(description="Google Play Store scraper for ASO")
    subparsers = parser.add_subparsers(dest="command")

    # App command
    app_parser = subparsers.add_parser("app", help="Get app details")
    app_parser.add_argument("app_id", help="Package name (e.g., com.mazii.dictionary)")
    app_parser.add_argument("--lang", default="en", help="Language code (default: en)")
    app_parser.add_argument("--country", default="us", help="Country code (default: us)")
    app_parser.add_argument("--countries", help="Comma-separated countries for multi-lookup")

    # Search command
    search_parser = subparsers.add_parser("search", help="Search apps")
    search_parser.add_argument("term", help="Search keyword")
    search_parser.add_argument("--lang", default="en", help="Language code")
    search_parser.add_argument("--country", default="us", help="Country code")
    search_parser.add_argument("--limit", type=int, default=30, help="Max results")

    # Reviews command
    reviews_parser = subparsers.add_parser("reviews", help="Fetch reviews")
    reviews_parser.add_argument("app_id", help="Package name")
    reviews_parser.add_argument("--lang", default="en", help="Language code")
    reviews_parser.add_argument("--country", default="us", help="Country code")
    reviews_parser.add_argument("--count", type=int, default=100, help="Number of reviews")
    reviews_parser.add_argument("--sort", default="newest", choices=["newest", "most_relevant"])

    # Suggest command
    suggest_parser = subparsers.add_parser("suggest", help="Get search suggestions")
    suggest_parser.add_argument("term", help="Search term")
    suggest_parser.add_argument("--country", default="us", help="Country code")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    result = None

    if args.command == "app":
        if args.countries:
            countries = [c.strip().lower() for c in args.countries.split(",")]
            result = fetch_app_multi_country(args.app_id, args.lang, countries)
        else:
            result = fetch_app(args.app_id, args.lang, args.country)

    elif args.command == "search":
        result = fetch_search(args.term, args.lang, args.country, args.limit)

    elif args.command == "reviews":
        result = fetch_reviews(args.app_id, args.lang, args.country, args.count, args.sort)

    elif args.command == "suggest":
        result = fetch_suggest(args.term, args.country)

    if result is not None:
        print(json.dumps(result, indent=2, ensure_ascii=False, default=str))
    else:
        print(json.dumps({"error": "No results or request failed"}, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
