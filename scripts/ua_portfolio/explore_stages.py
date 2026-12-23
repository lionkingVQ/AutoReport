#!/usr/bin/env python3
"""SỔ ĐĂNG KÝ SÂN của trang bổ — MỘT chỗ khai "trang này gồm những sân nào".

VÌ SAO CÓ FILE NÀY (Leader MKT chốt 03/09/2026: *"tab UA tách thành 1 artifact khác, xoá tab UA
khỏi report này; tương tự ARPPU và CR thành hai artifact nữa; bốn phiên làm song song rồi ghép lại
thành một file"*).

Trước lượt này, "trang gồm những sân nào" nằm rải ở BỐN chỗ: `explore_blocks.TABS` + `DEFAULT_TAB`,
nhánh `if ns == "uax"` của `stage_spec`, f-string của `document()` (pane `ua` dựng VÔ ĐIỀU KIỆN),
và bảng sân gõ tay thứ hai của `explore_gate`. Bốn phiên cùng sửa bốn chỗ đó là bốn lần xung đột ở
đúng những vùng lớn nhất của bộ dựng (`explore_blocks.py` 223 KB · `explore_gate.py` 426 KB).

Sổ này gom chúng lại thành MỘT bảng. Thêm một sân = thêm MỘT DÒNG ở đây; lần ghép bốn nhánh về
một file cũng chỉ là hợp bốn dòng đó lại.

LỜI HỨA ẤY LÀ ĐIỀU KHOẢN, KHÔNG PHẢI Ý ĐỊNH (04/09/2026). Đo lại nó trên chính file đang commit thì
nó sai ở CHÍN chỗ, mà chín chỗ ấy hỏng theo cùng một kiểu: sân mới lên trang, cổng vẫn in đủ số
phép, và nửa trang không phép nào đo. Nay `explore_gate.check_stage_wiring_x` (phép 37) đòi bảng sân
của cổng SINH RA từ sổ này, đòi mã của cổng và của bộ dựng khung không chứa một `ns` nào dưới dạng
chuỗi hằng, và đòi trang nói đúng sổ; `explore_selftest` nhóm O có bảy đòn bắn vào nó.

NĂM KHOÁ, và mỗi khoá trả lời một câu hỏi khác nhau:
  · `key`   — tên trên dòng lệnh (`--stages biz`) và hậu tố tên file;
  · `ns`    — tiền tố id trong DOM (`#uab-canvas`, `window.__UAB`);
  · `tab`   — mã pane (`#pane-biz`) và khoá `t` trong địa chỉ trang;
  · `pack`  — GÓI LÁ mà sân đọc. Ba sân của vũ trụ Business (`biz` · `arppu` · `cr`) dùng CHUNG
              một gói. ĐO THẬT 04/09/2026 trên một trang ba sân dựng trong bộ nhớ: phát một gói
              mỗi `pack` cho ra 544.806 B, phát theo `ns` cho ra 682.117 B — **137.311 B lặp
              nguyên xi** cho đúng cùng một bộ 400 lát, và không phép cổng nào so hai gói TRONG
              CÙNG một trang với nhau nên hai bản ấy sẽ trôi khỏi nhau ở lần dựng lát tiếp theo.
  · `kind`  — VŨ TRỤ SỐ. Nó chọn oracle Python của cổng (`explore_gate.KIND_DECL`) và khuôn dựng
              khung (`explore_blocks.KIND_SPEC`). Trước 04/09/2026 hai chỗ ấy là `if <sân này>: …
              else:`, nên MỌI sân lạ rơi vào nhánh cuối: nó lên trang mang tiền tố id của mình
              nhưng kể chuyện bằng bảng khai của sân khác — mọi con số đều thật, chỉ là chúng
              thuộc về một sân khác. Nay `kind` chưa khai là DỪNG SẠCH kèm tên nó.

              `kind` KHÔNG PHẢI `pack` VIẾT KHÁC. `pack` trả lời *"đọc bộ lát nào"*, `kind` trả
              lời *"bổ theo bộ điểm đầu và bộ chiều nào"* — và hai câu ấy tách nhau từ 04/09/2026:
              sân `arppu` đọc ĐÚNG gói `uab` của sân Business nhưng có bộ điểm đầu của riêng nó
              (`Số đơn` · `ARPPU`, đúng hai — Leader MKT chốt), nên nó khai `kind: price`. Khai
              `bus` cho nó là để cổng đem `BIZ_ROOTS` đi đo một sân không có ba điểm đầu ấy.
"""
from __future__ import annotations

# Thứ tự ở đây LÀ thứ tự tab trên trang. `info` (Appendix) luôn đứng cuối và không phải một sân —
# nó là nhà của khối đọc, phần Giới hạn và chú giải, nên mọi trang đều có nó.
REGISTRY = (
    {"key": "ua", "ns": "uax", "tab": "ua", "label": "UA", "pack": "uax", "kind": "ua"},
    {"key": "biz", "ns": "uab", "tab": "biz", "label": "Business", "pack": "uab", "kind": "bus"},
    # SÂN GIÁ (Leader MKT chốt 04/09/2026: *"anh muốn có 2 điểm đầu là ARPPU và Orders, từ đây
    # decomposition xuống, chỉ 2 điểm đầu này thôi"*). Cùng `pack` với sân Business — nó đọc ĐÚNG
    # gói lá ấy, nên trang ba sân vẫn nhúng đúng hai gói.
    # `kind` RIÊNG, không phải `bus`: `kind` chọn bộ điểm đầu và bộ chiều (`KIND_SPEC` bên bộ dựng,
    # `KIND_DECL` bên cổng). Sân này có HAI điểm đầu của riêng nó (`orders` · `arppu`) chứ không
    # phải ba điểm đầu của sân Business, nên khai `bus` là để cổng đem thước của sân kia đi đo nó.
    {"key": "arppu", "ns": "uap", "tab": "arppu", "label": "ARPPU",
     "pack": "uab", "kind": "price"},
)
INFO_TAB = ("info", "Appendix")

KEYS = tuple(s["key"] for s in REGISTRY)
TABS = tuple((s["tab"], s["label"]) for s in REGISTRY) + (INFO_TAB,)


def by_key(key: str) -> dict | None:
    return next((s for s in REGISTRY if s["key"] == key), None)


def by_tab(tab: str) -> dict | None:
    return next((s for s in REGISTRY if s["tab"] == tab), None)


def packs(keys=None) -> tuple:
    """Bộ `pack` của một bộ sân, KHÔNG LẶP và theo đúng thứ tự sổ.

    Gói lá là tài sản của `pack`, không của sân: ba sân vũ trụ Business đọc đúng một gói 137.255 B.
    Phát theo `ns` là nhúng cùng một bộ số hai lần trong một file, rồi để hai bản ấy trôi khỏi nhau
    ở lần dựng lát kế tiếp — và không phép cổng nào so hai gói trong CÙNG một trang với nhau.
    """
    ks = tuple(keys) if keys else KEYS
    return tuple(dict.fromkeys((by_key(k) or {}).get("pack") for k in ks if by_key(k)))


def parse(spec: str | None) -> tuple:
    """`"biz"` / `"ua,biz"` / None → bộ `key` hợp lệ, theo ĐÚNG thứ tự sổ.

    Mã lạ thì DỪNG SẠCH kèm danh sách hợp lệ — không im lặng dựng thiếu một sân. Một trang thiếu
    sân mà không ai báo là nửa trang không phép cổng nào đo tới.
    """
    if not spec:
        return KEYS
    want = [x.strip() for x in str(spec).split(",") if x.strip()]
    bad = [x for x in want if x not in KEYS]
    if bad:
        raise SystemExit(f"[sân] không có sân {bad} — sổ đăng ký đang khai {list(KEYS)}")
    return tuple(k for k in KEYS if k in want)


def suffix(keys: tuple) -> str:
    """Hậu tố tên file cho một BỘ SÂN — rỗng khi dựng đủ bộ.

    Đủ bộ thì tên file KHÔNG ĐỔI, và đó là điều khoản: bản ghép cuối cùng phải nằm đúng đường dẫn
    mà mọi link đã phát hành đang trỏ tới.
    """
    return "" if tuple(keys) == KEYS else "-" + "+".join(keys)
