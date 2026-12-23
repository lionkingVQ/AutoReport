"""Pull per-user DB tables for the iOS subscriber panel (read-only, via scripts/admin_db_query.py). No PII columns (no name/email/phone/dob/password/tokens)."""
import subprocess, sys
from pathlib import Path
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import paths  # noqa: E402
ROOT, D, SQLD = paths.REPO, paths.DATA, paths.SQL
SQLD.mkdir(parents=True, exist_ok=True)   # câu SQL có danh sách ID nhúng được sinh ở đây (ngoài git)

pr = pd.read_csv(D / "panel_periods.csv")
uids = sorted(set(int(x) for x in pr.uid.dropna().unique()))
L = ",".join(str(u) for u in uids)
print("panel users:", len(uids))

Q = {
 "user_dim": f"SELECT id AS user_id, country, language, membership, activate_flag, created_at, last_active, age_group, gender, difficulty_level, favourite_category, favourite_color, target, time_per_day, streak, total_xp, total_coin, total_gem, ai_gen_sketch_turns, (email IS NOT NULL AND email<>'') AS has_email, (password IS NOT NULL AND password<>'') AS has_password, deleted_at FROM `user` WHERE id IN ({L})",
 "device": f"SELECT user_id, device, platforms, platforms_version, app_version, active, created_at, updated_at FROM device WHERE user_id IN ({L})",
 "actions": f"SELECT user_id, picture_id, status, created_at, updated_at FROM user_picture_action WHERE user_id IN ({L})",
 "pictures": "SELECT p.id AS picture_id, p.purchase, p.difficulty, p.feeling, p.main_color, p.aspect_ratio, p.is_highlighted, p.number_pieces, p.freemode_pieces, p.version, p.created_at, p.deleted_flg, p.title, GROUP_CONCAT(DISTINCT c.name) AS cats, GROUP_CONCAT(DISTINCT col.name) AS colls FROM picture p LEFT JOIN picture_category pc ON pc.picture_id=p.id LEFT JOIN category c ON c.id=pc.category_id LEFT JOIN picture_collection pcol ON pcol.picture_id=p.id LEFT JOIN collection col ON col.id=pcol.collection_id GROUP BY p.id",
 "gems": f"SELECT user_id, type, amount, description, purchase_id, created_at FROM gems_transaction WHERE user_id IN ({L}) AND type<>'COIN_TO_GEM'",
 "coin_to_gem": f"SELECT user_id, COUNT(*) AS n, SUM(amount) AS amt, MIN(created_at) AS first_at, MAX(created_at) AS last_at FROM gems_transaction WHERE user_id IN ({L}) AND type='COIN_TO_GEM' GROUP BY user_id",
 "gifts": f"SELECT user_id, kind, milestone, picture_id, client_date, granted_at, acked_at, bookmarked FROM picture_gift WHERE user_id IN ({L})",
 "missions": f"SELECT user_id, mission_group, progress, created_at, updated_at FROM user_mission_progress WHERE user_id IN ({L})",
 "notifs": f"SELECT user_id, source, action_type, is_read, is_deleted, created_at FROM notification WHERE user_id IN ({L})",
 "posts": f"SELECT author_id AS user_id, id AS post_id, source_picture_id, media_source, created_at, deleted_at, is_taken_down FROM post WHERE author_id IN ({L})",
 "post_likes": f"SELECT user_id, post_id, created_at FROM post_like WHERE user_id IN ({L})",
 "likes_received": f"SELECT p.author_id AS user_id, COUNT(*) AS likes_received, MAX(pl.created_at) AS last_like FROM post_like pl JOIN post p ON p.id=pl.post_id WHERE p.author_id IN ({L}) GROUP BY p.author_id",
 "comments": f"SELECT author_id AS user_id, post_id, created_at, is_deleted FROM comment WHERE author_id IN ({L})",
 "follows": f"SELECT follower_id AS user_id, following_id, created_at FROM user_follow WHERE follower_id IN ({L})",
 "followers": f"SELECT following_id AS user_id, COUNT(*) AS followers FROM user_follow WHERE following_id IN ({L}) GROUP BY following_id",
 "pins": f"SELECT user_id, post_id, created_at FROM post_pin WHERE user_id IN ({L})",
 "feedback": f"SELECT user_id, rating, feedback, created_at FROM user_feedbacks WHERE user_id IN ({L})",
 "survey": f"SELECT user_id, country, type, survey, created_at FROM survey WHERE user_id IN ({L})",
 "ai_gen": f"SELECT user_id, type, created_at FROM log_gen_picture_by_ai WHERE user_id IN ({L})",
 "collection_unlock": f"SELECT user_id, collection_id, created_at FROM user_collection_un_lock WHERE user_id IN ({L})",
 "event_process": f"SELECT user_id, event_id, process, created_at, updated_at FROM user_event_process WHERE user_id IN ({L})",
 "purchase_log": f"SELECT user_id, product_id_sale, transaction_id, platforms, status_code, created_at FROM purchase_log WHERE user_id IN ({L})",
 "purchases_all": f"SELECT id, user_id, product_id, platforms, purchase_date, time_expired, active, transaction_id, country, exchange, created_at, updated_at FROM purchase WHERE user_id IN ({L})",
}
for name, sql in Q.items():
    f = SQLD / f"f2_{name}.sql"
    f.write_text(sql + "\n", encoding="utf-8")
    out = D / f"db_{name}.csv"
    r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(ROOT / "scripts" / "admin_db_query.py"), "--product", "AA", "--db", "artasy", "--sql-file", str(f), "--format", "csv", "--out", str(out)],
                       capture_output=True, text=True, encoding="utf-8", cwd=str(ROOT))
    msg = (r.stdout.strip().splitlines() or [""])[-1] if r.returncode == 0 else ("ERR " + (r.stderr.strip().splitlines() or [""])[-1])
    print(f"{name:18s} {msg[-110:]}")
