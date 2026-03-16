#!/usr/bin/env python3
"""Simple key-value database backed by SQLite."""
import sqlite3, argparse, json, os
def get_db(path):
    c = sqlite3.connect(path); c.execute("CREATE TABLE IF NOT EXISTS kv(key TEXT PRIMARY KEY, value TEXT)"); return c
def main():
    p = argparse.ArgumentParser(); p.add_argument("--db", default="kv.db")
    sub = p.add_subparsers(dest="cmd")
    a = sub.add_parser("set"); a.add_argument("key"); a.add_argument("value")
    a = sub.add_parser("get"); a.add_argument("key")
    a = sub.add_parser("del"); a.add_argument("key")
    sub.add_parser("list"); sub.add_parser("dump")
    a = sub.add_parser("search"); a.add_argument("pattern")
    args = p.parse_args(); db = get_db(args.db)
    if args.cmd == "set": db.execute("INSERT OR REPLACE INTO kv VALUES(?,?)", (args.key, args.value)); db.commit()
    elif args.cmd == "get":
        r = db.execute("SELECT value FROM kv WHERE key=?", (args.key,)).fetchone()
        print(r[0] if r else f"Key not found: {args.key}")
    elif args.cmd == "del": db.execute("DELETE FROM kv WHERE key=?", (args.key,)); db.commit()
    elif args.cmd == "list":
        for r in db.execute("SELECT key FROM kv ORDER BY key"): print(r[0])
    elif args.cmd == "dump":
        print(json.dumps(dict(db.execute("SELECT key,value FROM kv").fetchall()), indent=2))
    elif args.cmd == "search":
        for r in db.execute("SELECT key,value FROM kv WHERE key LIKE ?", (f"%{args.pattern}%",)): print(f"{r[0]}: {r[1]}")
if __name__ == "__main__": main()
