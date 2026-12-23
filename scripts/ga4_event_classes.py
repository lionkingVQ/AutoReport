"""Shared GA4 event classification helpers for active-return retention."""

from __future__ import annotations

import json
from functools import lru_cache
from typing import Any

from ga4_bq_query import repo_path

import sys as _sys_pc
from pathlib import Path as _Path_pc
_sys_pc.path.insert(0, str(_Path_pc(__file__).resolve().parents[0]))
from product import load_product_json  # noqa: E402


DEFAULT_EVENT_CLASSES_CONFIG = "config/ga4_event_classes.json"


def _string_list(payload: dict[str, Any], key: str) -> tuple[str, ...]:
    values = payload.get(key)
    if not isinstance(values, list):
        raise ValueError(f"{DEFAULT_EVENT_CLASSES_CONFIG}: {key} must be a list")
    output: list[str] = []
    seen: set[str] = set()
    for value in values:
        text = str(value).strip()
        if not text or text in seen:
            continue
        output.append(text)
        seen.add(text)
    return tuple(output)


@lru_cache(maxsize=8)
def load_event_classes(path_text: str = DEFAULT_EVENT_CLASSES_CONFIG) -> dict[str, Any]:
    path = repo_path(path_text, must_exist=True)
    payload = load_product_json(path)
    active_day_rule = str(payload.get("active_day_rule") or "").strip()
    if not active_day_rule:
        raise ValueError(f"{path_text}: active_day_rule is required")
    passive_events_exact = _string_list(payload, "passive_events_exact")
    return {
        "active_day_rule": active_day_rule,
        "passive_events_exact": passive_events_exact,
        "_passive_events_exact_set": frozenset(passive_events_exact),
        "passive_events_prefix": _string_list(payload, "passive_events_prefix"),
        "_path": path_text,
        "_note": str(payload.get("_note") or ""),
    }


def is_passive_event(event_name: str | None, event_classes: dict[str, Any] | None = None) -> bool:
    classes = event_classes or load_event_classes()
    text = str(event_name or "")
    exact_set = classes.get("_passive_events_exact_set") or frozenset(classes["passive_events_exact"])
    return text in exact_set or any(
        text.startswith(prefix) for prefix in classes["passive_events_prefix"]
    )


def is_active_retention_event(event_name: str | None, event_classes: dict[str, Any] | None = None) -> bool:
    text = str(event_name or "")
    return bool(text) and not is_passive_event(text, event_classes)


def _sql_literal(value: str) -> str:
    return "'" + value.replace("\\", "\\\\").replace("'", "\\'") + "'"


def passive_event_sql_condition(
    event_name_expr: str = "event_name",
    event_classes: dict[str, Any] | None = None,
) -> str:
    classes = event_classes or load_event_classes()
    value_expr = f"COALESCE({event_name_expr}, '')"
    terms: list[str] = []
    exact = list(classes["passive_events_exact"])
    if exact:
        terms.append(f"{value_expr} IN ({', '.join(_sql_literal(value) for value in exact)})")
    for prefix in classes["passive_events_prefix"]:
        terms.append(f"STARTS_WITH({value_expr}, {_sql_literal(prefix)})")
    return "(" + " OR ".join(terms or ["FALSE"]) + ")"


def active_event_sql_condition(
    event_name_expr: str = "event_name",
    event_classes: dict[str, Any] | None = None,
) -> str:
    value_expr = f"COALESCE({event_name_expr}, '')"
    return f"({value_expr} != '' AND NOT {passive_event_sql_condition(event_name_expr, event_classes)})"


def event_class_manifest(event_classes: dict[str, Any] | None = None) -> dict[str, Any]:
    classes = event_classes or load_event_classes()
    return {
        "active_day_rule": classes["active_day_rule"],
        "passive_events_exact_count": len(classes["passive_events_exact"]),
        "passive_events_prefix": list(classes["passive_events_prefix"]),
        "event_classes_config": classes["_path"],
    }
