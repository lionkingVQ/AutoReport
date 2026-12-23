"""Đường dẫn dùng chung của nghiên cứu hủy gia hạn iOS (20/10/2026).

Mã nằm trong repo (thư mục này). Dữ liệu và kết quả nằm ở thư mục làm việc KHÔNG theo git
(~480 MB, có ID người dùng nên không bao giờ đưa vào repo):

    products/<MÃ>/scratchpad/cancel-behavior-20261020/{data,sql,out}

Đổi chỗ bằng biến môi trường CANCEL_STUDY_WORKDIR (đường dẫn thư mục).
"""
import os
from pathlib import Path

CODE = Path(__file__).resolve().parent            # scripts/sql/aa_cancel_behavior_20261020
REPO = CODE.parents[2]                            # gốc repo
PRODUCT = "AA"
STUDY = "cancel-behavior-20261020"
WORK = Path(os.environ.get("CANCEL_STUDY_WORKDIR") or REPO / "products" / PRODUCT / "scratchpad" / STUDY)
DATA = WORK / "data"          # CSV kéo về + data/pq (parquet)
SQL = WORK / "sql"            # câu SQL có danh sách ID nhúng, sinh lúc chạy (không theo git)
OUT = WORK / "out"            # kết quả từng mô-đun


def rel(p):
    """Đường dẫn tương đối so với gốc repo nếu nằm trong repo (scripts/ga4_bq_query.py đòi vậy), không thì tuyệt đối."""
    p = Path(p).resolve()
    try:
        return p.relative_to(REPO).as_posix()
    except ValueError:
        return str(p)
