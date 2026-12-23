#!/usr/bin/env python3
"""Loop Framework — CONTEXT REGISTRY. Đọc _registry.json, resolve context → family/verifier/adapter.

Tên file KHÔNG được là `registry.py`: trùng tên với scripts/registry.py (registry sản phẩm) rồi bị che."""
import sys, json, importlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core


def load():
    if not core.REGISTRY_FILE.exists():
        return []
    return json.loads(core.REGISTRY_FILE.read_text(encoding="utf-8"))


def get(cid):
    for e in load():
        if e["id"] == cid:
            return e
    raise SystemExit(f"Context không có trong registry: {cid}. Có: {[e['id'] for e in load()]}")


def resolve(cid):
    e = get(cid)
    fam = importlib.import_module("family_" + e["family"])
    ver = importlib.import_module("verifier_" + e["verifier"])
    ad = importlib.import_module("adapter_" + e["adapter"])
    return e, fam, ver, ad, core.ctx_paths(cid)
