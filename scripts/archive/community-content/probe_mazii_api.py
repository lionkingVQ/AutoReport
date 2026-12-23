"""Probe Mazii API endpoints + auth methods để discover post API.

Strategy:
1. Try various base URLs
2. Try various auth header formats
3. Try GET endpoints first (read-only, safe)
4. Once auth confirmed, try identifying community POST endpoint
"""
import io
import json
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

TOKEN = "0eca6fe632636f2ddefe663147b20435"  # luongtd1@gmail.com
EMAIL = "luongtd1@gmail.com"

# Common Mazii API base URLs
BASE_URLS = [
    "https://api.mazii.net",
    "https://mazii.net/api",
    "https://api.mazii.net/api",
    "https://app.mazii.net/api",
    "https://sv1.mazii.net",
]

# Common auth header formats
AUTH_HEADERS = [
    {"Authorization": f"Bearer {TOKEN}"},
    {"Authorization": f"Token {TOKEN}"},
    {"Authorization": TOKEN},
    {"X-Access-Token": TOKEN},
    {"X-Auth-Token": TOKEN},
    {"X-Token": TOKEN},
    {"token": TOKEN},
    {"access_token": TOKEN},
]

# Common endpoints to probe
ENDPOINTS_GET = [
    "/community",
    "/community/posts",
    "/community/post",
    "/post",
    "/posts",
    "/me",
    "/user/profile",
    "/profile",
    "/v1/community/posts",
    "/v1/post",
    "/v2/community/posts",
]


def probe_url(url: str, headers: dict, timeout: int = 5) -> dict:
    """Try GET request, return summary."""
    try:
        resp = requests.get(url, headers=headers, timeout=timeout)
        ct = resp.headers.get("content-type", "")
        return {
            "status": resp.status_code,
            "content_type": ct,
            "size": len(resp.content),
            "body_preview": resp.text[:200] if "json" in ct or "text" in ct else "(binary)",
        }
    except requests.exceptions.RequestException as e:
        return {"status": "ERROR", "error": str(e)[:100]}


def main():
    print(f"Probing Mazii API với token = {TOKEN[:8]}...")
    print(f"Email: {EMAIL}\n")

    # Step 1: Test if base URLs respond at all (no auth)
    print("=" * 70)
    print("STEP 1: Probe base URLs (no auth) — check which alive")
    print("=" * 70)
    alive_bases = []
    for base in BASE_URLS:
        result = probe_url(base, {}, timeout=5)
        status = result.get("status")
        print(f"  {base:40s} → {status}")
        if status not in ("ERROR",) and status != 404:
            alive_bases.append(base)

    if not alive_bases:
        print("\nKhông base URL nào alive. Có thể domain Mazii khác.")
        print("Thử thêm: mazii.com, app.mazii.com, hoặc check actual domain in Mazii app/web.")
        return

    print(f"\nAlive bases: {alive_bases}")

    # Step 2: Test GET /me or /profile để verify auth
    print(f"\n{'=' * 70}")
    print("STEP 2: Try GET /me hoặc /profile — verify auth header format")
    print(f"{'=' * 70}")

    auth_works = []
    for base in alive_bases:
        for ep in ["/me", "/user/profile", "/profile", "/auth/me", "/v1/me"]:
            for auth in AUTH_HEADERS:
                url = base + ep
                result = probe_url(url, auth)
                if result.get("status") == 200:
                    auth_name = list(auth.keys())[0]
                    print(f"  ✓ {url}  |  header {auth_name}  →  200")
                    print(f"    Body: {result['body_preview']}")
                    auth_works.append((base, ep, auth))
                    break

    if auth_works:
        print(f"\nAuth works! {len(auth_works)} combo(s) found")
    else:
        print("\nNo /me endpoint found. Em sẽ thử community endpoints với raw token.")

    # Step 3: Probe community endpoints
    print(f"\n{'=' * 70}")
    print("STEP 3: Probe community endpoints với token raw")
    print(f"{'=' * 70}")

    for base in alive_bases:
        for ep in ENDPOINTS_GET:
            url = base + ep
            # Try with raw token in 2 most common headers
            for auth in [{"Authorization": f"Bearer {TOKEN}"}, {"X-Access-Token": TOKEN}, {"token": TOKEN}]:
                result = probe_url(url, auth, timeout=4)
                status = result.get("status")
                if status == 200:
                    auth_name = list(auth.keys())[0]
                    print(f"  ✓ {url}  |  header {auth_name}  →  200")
                    print(f"    Content-type: {result.get('content_type')}")
                    print(f"    Body: {result['body_preview']}")
                    print()


if __name__ == "__main__":
    main()
