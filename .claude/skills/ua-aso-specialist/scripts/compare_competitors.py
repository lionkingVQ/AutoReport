#!/usr/bin/env python3
"""
Compare target app vs competitors across App Store and/or Play Store.
Aggregates data from fetch_itunes.py and fetch_playstore.py.

Usage:
    python compare_competitors.py \
        --store appstore \
        --target-id 899656612 \
        --competitor-ids 123456,789012 \
        --countries JP,VN \
        --output comparison.json

    python compare_competitors.py \
        --store playstore \
        --target-id com.mazii.dictionary \
        --competitor-ids com.takoboto.godan,com.jlptgo.app \
        --countries vn,jp \
        --lang vi \
        --output comparison.json
"""

import argparse
import json
import sys
import os
import time

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def run_itunes_lookup(app_id, country):
    """Use fetch_itunes.py to lookup an app."""
    import subprocess
    result = subprocess.run(
        [sys.executable, os.path.join(SCRIPT_DIR, "fetch_itunes.py"),
         "lookup", str(app_id), "--country", country],
        capture_output=True, text=True, timeout=60
    )
    if result.returncode == 0 and result.stdout.strip():
        return json.loads(result.stdout)
    return None


def run_playstore_lookup(app_id, lang, country):
    """Use fetch_playstore.py to lookup an app."""
    import subprocess
    result = subprocess.run(
        [sys.executable, os.path.join(SCRIPT_DIR, "fetch_playstore.py"),
         "app", app_id, "--lang", lang, "--country", country],
        capture_output=True, text=True, timeout=60
    )
    if result.returncode == 0 and result.stdout.strip():
        return json.loads(result.stdout)
    return None


def compare_apps(apps_data, store):
    """Generate comparison summary from collected data."""
    if not apps_data:
        return {"error": "No data collected"}

    comparison = {
        "store": store,
        "apps": [],
        "keyword_analysis": {},
        "summary": {},
    }

    for app_id, countries_data in apps_data.items():
        for country, data in countries_data.items():
            if not data:
                continue

            if store == "appstore":
                entry = {
                    "app_id": app_id,
                    "country": country,
                    "name": data.get("trackName", ""),
                    "title_length": data.get("trackName_length", 0),
                    "rating": data.get("averageUserRating", 0),
                    "rating_count": data.get("userRatingCount", 0),
                    "price": data.get("formattedPrice", ""),
                    "screenshot_count": data.get("screenshotCount", 0),
                    "file_size_mb": data.get("fileSizeMB", 0),
                    "last_updated": data.get("currentVersionReleaseDate", ""),
                    "version": data.get("version", ""),
                    "category": data.get("primaryGenreName", ""),
                    "languages": len(data.get("languageCodesISO2A", [])),
                    "description_length": data.get("description_length", 0),
                    "has_release_notes": bool(data.get("releaseNotes", "")),
                    "release_notes_length": data.get("releaseNotes_length", 0),
                }
            else:  # playstore
                entry = {
                    "app_id": app_id,
                    "country": country,
                    "name": data.get("title", ""),
                    "title_length": data.get("title_length", 0),
                    "rating": data.get("score", 0),
                    "rating_count": data.get("ratings", 0),
                    "review_count": data.get("reviews", 0),
                    "price": "Free" if data.get("free") else str(data.get("price", "")),
                    "installs": data.get("installs", ""),
                    "screenshot_count": data.get("screenshotCount", 0),
                    "has_video": bool(data.get("video")),
                    "has_feature_graphic": bool(data.get("headerImage")),
                    "size": data.get("size", ""),
                    "last_updated": data.get("lastUpdatedOn", ""),
                    "version": data.get("version", ""),
                    "category": data.get("genre", ""),
                    "contains_ads": data.get("containsAds", False),
                    "offers_iap": data.get("offersIAP", False),
                    "summary_length": data.get("summary_length", 0),
                    "description_length": data.get("description_length", 0),
                    "has_whats_new": bool(data.get("recentChanges")),
                    "whats_new_length": data.get("recentChanges_length", 0),
                    "similar_apps_count": len(data.get("similarApps", [])),
                }

            comparison["apps"].append(entry)

    # Generate summary stats
    if comparison["apps"]:
        ratings = [a["rating"] for a in comparison["apps"] if a.get("rating")]
        screenshots = [a["screenshot_count"] for a in comparison["apps"]]

        comparison["summary"] = {
            "total_apps_compared": len(set(a["app_id"] for a in comparison["apps"])),
            "total_countries": len(set(a["country"] for a in comparison["apps"])),
            "avg_rating": round(sum(ratings) / len(ratings), 2) if ratings else 0,
            "max_rating": max(ratings) if ratings else 0,
            "min_rating": min(ratings) if ratings else 0,
            "avg_screenshots": round(sum(screenshots) / len(screenshots), 1) if screenshots else 0,
        }

    return comparison


def main():
    parser = argparse.ArgumentParser(description="Compare apps for ASO competitive analysis")
    parser.add_argument("--store", required=True, choices=["appstore", "playstore"],
                        help="Which store to compare on")
    parser.add_argument("--target-id", required=True,
                        help="Target app ID (iTunes ID or package name)")
    parser.add_argument("--competitor-ids", required=True,
                        help="Comma-separated competitor app IDs")
    parser.add_argument("--countries", default="us",
                        help="Comma-separated country codes (default: us)")
    parser.add_argument("--lang", default="en",
                        help="Language for Play Store (default: en)")
    parser.add_argument("--output", help="Output file path (default: stdout)")

    args = parser.parse_args()

    all_ids = [args.target_id] + [c.strip() for c in args.competitor_ids.split(",")]
    countries = [c.strip().lower() for c in args.countries.split(",")]

    print(f"Comparing {len(all_ids)} apps across {len(countries)} countries on {args.store}...",
          file=sys.stderr)

    # Collect data
    apps_data = {}
    for app_id in all_ids:
        apps_data[app_id] = {}
        for country in countries:
            print(f"  Fetching {app_id} ({country})...", file=sys.stderr)
            if args.store == "appstore":
                data = run_itunes_lookup(app_id, country.upper())
            else:
                data = run_playstore_lookup(app_id, args.lang, country)
            apps_data[app_id][country] = data
            time.sleep(2)  # rate limiting

    # Compare
    comparison = compare_apps(apps_data, args.store)

    # Mark target vs competitors
    comparison["target_id"] = args.target_id
    comparison["competitor_ids"] = [c.strip() for c in args.competitor_ids.split(",")]

    output = json.dumps(comparison, indent=2, ensure_ascii=False, default=str)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"Results saved to {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
