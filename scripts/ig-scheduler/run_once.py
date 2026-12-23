#!/usr/bin/env python3
"""
run_once.py — Xử lý 1 lượt: đăng/đẩy mọi post 'scheduled' tới hạn (hoặc mode 'ahead'), lưu sau MỖI bài, rồi thoát.
Dùng thủ công hoặc cho cron. In tiến độ ra stdout (OK/FAIL/DONE).
"""
import sys, os, json
from datetime import datetime
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import registry

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "schedule.json"


def main():
    posts = json.loads(DATA.read_text(encoding="utf-8"))
    now = datetime.now().strftime("%Y-%m-%dT%H:%M")
    todo = [p for p in posts if p.get("status") == "scheduled"
            and (registry.schedule_mode(p.get("platform", "")) == "ahead"
                 or (p.get("scheduled_time") and p["scheduled_time"][:16] <= now))]
    print(f"START {len(todo)} bài cần xử lý", flush=True)
    for p in todo:
        ch = registry.find_channel(p.get("platform", ""), p.get("channel", ""))
        res = registry.publish(p.get("platform", ""), p, ch)
        if res.get("ok"):
            p["status"] = ("draft_sent" if res.get("draft")
                           else "scheduled_up" if res.get("scheduled") else "posted")
            p["post_id"] = res.get("post_id", "")
            p["post_url"] = res.get("post_url", "")
            p["note"] = res.get("note", "")
            p["posted_at"] = datetime.now().isoformat()
            print(f"OK {p.get('platform')} {p.get('scheduled_time')} -> {p.get('post_url') or res.get('note','')}", flush=True)
        else:
            p["status"] = "failed"
            p["error"] = res.get("error", "?")
            print(f"FAIL {p.get('platform')} {p.get('scheduled_time')} -> {p.get('error')}", flush=True)
        DATA.write_text(json.dumps(posts, ensure_ascii=False, indent=2), encoding="utf-8")
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
