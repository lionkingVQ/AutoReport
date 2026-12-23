#!/usr/bin/env python3
"""Doc read-only he thong admin noi bo cua MOT san pham (MySQL).

Product-agnostic: creds doc theo --product tu config/admin-db-<MA>-credentials.json
(gitignore). KHONG hardcode dinh danh san pham hay password trong script.

Chi cho phep SELECT/SHOW/DESCRIBE/EXPLAIN/WITH — moi lenh ghi (INSERT/UPDATE/
DELETE/DROP/ALTER/CREATE/TRUNCATE/GRANT/REPLACE/SET/CALL...) bi chan.

Vi du:
  python scripts/admin_db_query.py --product ART --schema
  python scripts/admin_db_query.py --product ART --db <db> --sql "SELECT ... LIMIT 50"
  python scripts/admin_db_query.py --product ART --db <db> --sql-file scripts/sql/x.sql \
      --format csv --out "products/ART/Raw Data/AdminDB/x.csv"
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]

WRITE_TOKENS = re.compile(
    r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|TRUNCATE|GRANT|REVOKE|REPLACE|"
    r"MERGE|CALL|LOCK|UNLOCK|SET|RENAME|LOAD|HANDLER|DO|FLUSH|KILL|"
    r"INTO\s+OUTFILE|INTO\s+DUMPFILE)\b",
    re.IGNORECASE,
)
READ_START = re.compile(r"^\s*(SELECT|SHOW|DESCRIBE|DESC|EXPLAIN|WITH)\b", re.IGNORECASE)


def cred_path(product: str) -> Path:
    return REPO / "config" / f"admin-db-{product}-credentials.json"


def load_conf(product: str):
    p = cred_path(product)
    if not p.exists():
        sys.exit(f"THIEU creds cho {product}: {p} (xem config/credentials-registry.md)")
    return json.loads(p.read_text(encoding="utf-8"))


def connect(conf, retries=5, backoff=3):
    try:
        import pymysql
    except ImportError:
        sys.exit("Thieu pymysql -> chay: python -m pip install pymysql (hoac python setup.py)")
    import time
    last = None
    for i in range(retries):
        try:
            return pymysql.connect(
                host=conf["host"], port=int(conf["port"]),
                user=conf["user"], password=conf["password"],
                database=conf.get("database") or None,
                connect_timeout=15, read_timeout=180,
                charset="utf8mb4", cursorclass=pymysql.cursors.Cursor,
            )
        except Exception as e:  # mang noi bo chap chon -> thu lai
            last = e
            if i < retries - 1:
                sys.stderr.write(f"[connect retry {i+1}/{retries}] {e}\n")
                time.sleep(backoff * (i + 1))
    raise last


def strip_comments(sql: str) -> str:
    """Bo ghi chu SQL (-- dong, # dong, /* khoi */) truoc khi kiem: file .sql co
    dong mo ta o dau thi van chay duoc, va chu trong ghi chu khong bi doc nham la lenh ghi."""
    sql = re.sub(r"/\*.*?\*/", " ", sql, flags=re.DOTALL)
    return "\n".join(re.sub(r"(--|#).*$", "", line) for line in sql.splitlines())


def guard(sql: str) -> str:
    sql = strip_comments(sql)
    stmts = [s for s in sql.split(";") if s.strip()]
    if len(stmts) != 1:
        sys.exit("Chi cho phep DUNG 1 cau lenh, khong noi nhieu cau bang ';'.")
    s = stmts[0]
    if not READ_START.match(s):
        sys.exit("Chi cho phep SELECT/SHOW/DESCRIBE/EXPLAIN/WITH.")
    if WRITE_TOKENS.search(s):
        sys.exit("Phat hien tu khoa GHI -> tu choi (script read-only).")
    return s


def run(cur, sql):
    cur.execute(sql)
    cols = [d[0] for d in cur.description] if cur.description else []
    return cols, cur.fetchall()


def emit(cols, rows, fmt, out):
    if out:
        Path(out).parent.mkdir(parents=True, exist_ok=True)
        with open(out, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(cols)
            w.writerows(rows)
        print(f"OK -> {out} ({len(rows)} dong)")
        return
    if fmt == "csv":
        w = csv.writer(sys.stdout)
        w.writerow(cols)
        w.writerows(rows)
    else:
        print(" | ".join(cols))
        for r in rows:
            print(" | ".join("" if v is None else str(v) for v in r))
        print(f"[{len(rows)} dong]")


def schema(cur):
    cur.execute("SHOW DATABASES")
    dbs = [r[0] for r in cur.fetchall()]
    sysdbs = {"information_schema", "mysql", "performance_schema", "sys"}
    print("DATABASES:", ", ".join(dbs))
    for db in dbs:
        if db in sysdbs:
            continue
        cur.execute(
            "SELECT table_name, table_rows FROM information_schema.tables "
            "WHERE table_schema=%s ORDER BY table_rows DESC", (db,),
        )
        tbls = cur.fetchall()
        print(f"\n=== {db} : {len(tbls)} bang (table_rows uoc luong) ===")
        for name, approx in tbls:
            print(f"  {name}: ~{approx}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--product", required=True, help="Ma san pham (vd ART)")
    ap.add_argument("--schema", action="store_true", help="Liet ke DB/bang + so dong uoc luong")
    ap.add_argument("--db", help="Chon database")
    ap.add_argument("--sql", help="Cau SELECT/SHOW read-only")
    ap.add_argument("--sql-file", help="File .sql (1 cau read-only)")
    ap.add_argument("--format", choices=["table", "csv"], default="table")
    ap.add_argument("--out", help="Ghi CSV ra file")
    args = ap.parse_args()

    conf = load_conf(args.product)
    if args.db:
        conf["database"] = args.db
    con = connect(conf)
    try:
        cur = con.cursor()
        if args.schema:
            schema(cur)
            return
        sql = args.sql
        if args.sql_file:
            sql = Path(args.sql_file).read_text(encoding="utf-8")
        if not sql:
            sys.exit("Can --schema hoac --sql/--sql-file.")
        cols, rows = run(cur, guard(sql))
        emit(cols, rows, args.format, args.out)
    finally:
        con.close()


if __name__ == "__main__":
    main()
