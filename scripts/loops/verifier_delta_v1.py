#!/usr/bin/env python3
"""Loop Framework — VERIFIER 'delta_v1' (vỏ mỏng). PRODUCT-AGNOSTIC. Chủ: loops. Hợp đồng: contract.md §4.18.

context_registry nạp verifier theo tên module `verifier_<tên>` → context `autopilot--google-ads--all` khai
`"verifier": "delta_v1"`. Thân nằm trong verifier_delta.py (THÊM v1, delta-v0 giữ nguyên): CONFIG_V1, score_v1,
build_aggregates_v1 = delta-v0 + ε (độ co giãn), CPR3, đối chứng organic, nền nhiễu từ ngày giả (placebo).

CHỜ DUYỆT: người duyệt verifier ký sau khi `audit` cho thấy WIN/CUT tách khỏi nhiễu ngày giả. Trước đó context giữ
gate vàng — bài học chỉ sinh đề xuất, không mở AUTO cho luật nào. Đổi CONFIG_V1 = phiên bản mới, duyệt lại.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import verifier_delta as _vd  # noqa: E402

VERSION = _vd.VERSION_V1
APPROVED_BY = "(chờ duyệt)"
APPROVED_DATE = None
MONEY_FIELD = "net_cpa_delta"
CONFIG = _vd.CONFIG_V1


def score(units):
    return _vd.score_v1(units)


def build_aggregates(units):
    return _vd.build_aggregates_v1(units)
