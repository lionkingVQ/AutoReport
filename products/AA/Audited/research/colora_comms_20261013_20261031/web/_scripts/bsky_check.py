"""Doc ho so Bluesky colora.bsky.social (API cong khai) va mot vai bai moi nhat."""
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W
r = W.fetch("https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile?actor=colora.bsky.social", label="bsky-profile", ua="chrome", tag="bsky")
print(r["status"], r["text"][:800])
time.sleep(1)
r2 = W.fetch("https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed?actor=colora.bsky.social&limit=10", label="bsky-feed", ua="chrome", tag="bskyfeed")
print(r2["status"], r2["text"][:1500])
