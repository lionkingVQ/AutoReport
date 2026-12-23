from __future__ import annotations

import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Callable


if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except AttributeError:
        pass


SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parents[1]
TEMPLATE_DIR = ROOT / ".claude" / "skills" / "designer-aso" / "templates"

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from product import product_info_dir  # noqa: E402
from frame_compose import compose_html  # noqa: E402

# Phải nằm SAU dòng import: bản cũ gọi product_info_dir ở trên dòng import nên bài kiểm
# chết bằng NameError — cổng canh độ đồng đều cả bộ ảnh coi như không tồn tại.
UI_DIR = product_info_dir("app-ui")
import render_batch as render_batch_module  # noqa: E402

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402


BASE_FRAME = {
    "order": 1,
    "role": "hook",
    "headline": "Learn Japanese",
    "subcaption": "Fast daily lessons",
    "bg": "#DDE8FC",
    "app_image": None,
}

OVERRIDE_FRAME = {
    "order": 2,
    "role": "hook",
    "headline": "Learn Japanese",
    "subcaption": "Fast daily lessons",
    "app_image": None,
    "band_h": 0.42,
    "device_style": "none",
    "font_scale": 1.3,
    "highlight_color": "#FFD400",
    "bg": "#DDE8FC",
}

ACTION_BAND_FRAME = {
    "order": 3,
    "role": "action",
    "headline": "Start Today",
    "subcaption": "Build your habit",
    "bg": "#DDE8FC",
    "app_image": None,
    "band_pos": "bottom",
}


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def prepare_brand_json(work_dir: Path) -> Path:
    source = product_info_dir()
    brand_pack = work_dir / "brand-pack"
    brand_pack.mkdir(parents=True, exist_ok=True)
    for filename in [
        "brand-guideline.md",
        "ai-image-gen-reference-spec.md",
        "aso-screenshot-guideline.md",
        "aso-screenshot-layout-by-store.json",
    ]:
        shutil.copy2(source / filename, brand_pack / filename)
    token_path = source / "brand-tokens.json"
    if token_path.is_file():
        shutil.copy2(token_path, brand_pack / token_path.name)
    (brand_pack / "brand-assets" / "mascot").mkdir(parents=True, exist_ok=True)
    # Chép cả thư mục font. Trước đây bộ dựng bản tạm chỉ chép .md/.json nên brand pack
    # tạm LUÔN thiếu font — mà thiếu font giờ là lỗi thật (ảnh ra sai nhận diện), nên bài
    # kiểm phải dựng bản tạm ĐẦY ĐỦ thay vì trông chờ cổng bỏ qua.
    fonts_src = source / "brand-assets" / "fonts"
    if fonts_src.is_dir():
        shutil.copytree(fonts_src, brand_pack / "brand-assets" / "fonts", dirs_exist_ok=True)

    out = work_dir / "brand.json"
    result = subprocess.run(
        [
            sys.executable,
            str(SCRIPT_DIR / "resolve_brand_pack.py"),
            "--out",
            str(out),
            "--brand-pack",
            str(brand_pack),
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
    )
    if result.returncode != 0:
        raise AssertionError(result.stderr.strip() or result.stdout.strip())
    return out


def css_vars(path: Path) -> dict[str, str]:
    html = path.read_text(encoding="utf-8")
    return {match.group(1): match.group(2).strip() for match in re.finditer(r"--([a-z0-9-]+):\s*([^;]+);", html)}


def band_h(vars_: dict[str, str]) -> float:
    return float(vars_["band-h"].rstrip("%")) / 100.0


def headline_size(vars_: dict[str, str]) -> int:
    return int(vars_["headline-size"].rstrip("px"))


def sub_size(vars_: dict[str, str]) -> int:
    return int(vars_["sub-size"].rstrip("px"))


def frame_classes(path: Path) -> set[str]:
    html = path.read_text(encoding="utf-8")
    match = re.search(r'<div class="frame\s+([^"]+)"', html)
    if not match:
        raise AssertionError(f"frame class not found in {path}")
    return set(match.group(1).split())


def require_band_class(path: Path, expected: str, forbidden: str) -> None:
    classes = frame_classes(path)
    if expected not in classes or forbidden in classes:
        raise AssertionError(f"expected {expected} without {forbidden}; classes={sorted(classes)}")


def compose_case(
    work_dir: Path,
    brand_json: Path,
    frame: dict[str, Any],
    name: str,
    mode: str,
    set_device_style: str | None = None,
    set_layout: str | None = None,
    set_band_pos: str | None = None,
) -> tuple[dict[str, Any], dict[str, str], Path]:
    out_html = work_dir / f"{name}.html"
    result = compose_html(
        brand_json=brand_json,
        template_dir=TEMPLATE_DIR,
        store="apple",
        device="iphone69",
        locale="en",
        style_key="B",
        frame=frame,
        ui_dir=UI_DIR,
        out_html=out_html,
        placeholder_ok=True,
        mode=mode,
        set_device_style=set_device_style,
        set_layout=set_layout,
        set_band_pos=set_band_pos,
    )
    return result, css_vars(out_html), out_html


def require_flags(flags: list[str], expected: set[str]) -> None:
    missing = sorted(expected.difference(flags))
    if missing:
        raise AssertionError(f"missing flags: {missing}; got={flags}")


def forbid_basic_ignored(flags: list[str]) -> None:
    unexpected = [flag for flag in flags if flag.startswith("basic_ignored_override:")]
    if unexpected:
        raise AssertionError(f"unexpected basic_ignored_override flags: {unexpected}")


def case_basic(work_dir: Path, brand_json: Path) -> str:
    result_1, vars_1, _ = compose_case(work_dir, brand_json, BASE_FRAME, "basic_frame_1", "basic")
    result_2, vars_2, _ = compose_case(work_dir, brand_json, OVERRIDE_FRAME, "basic_frame_2", "basic")
    action_result, _, action_html = compose_case(work_dir, brand_json, ACTION_BAND_FRAME, "basic_action_band", "basic")
    band_1 = band_h(vars_1)
    band_2 = band_h(vars_2)
    size_1 = headline_size(vars_1)
    size_2 = headline_size(vars_2)
    if not math.isclose(band_1, band_2, rel_tol=0.0, abs_tol=1e-9):
        raise AssertionError(f"basic band_h differs: {band_1} vs {band_2}")
    if not math.isclose(band_2, 0.25, rel_tol=0.0, abs_tol=0.02):
        raise AssertionError(f"basic band_h is not ~0.25: {band_2}")
    if size_1 != size_2:
        raise AssertionError(f"basic headline-size differs: {size_1} vs {size_2}")
    require_flags(
        result_2["flags"],
        {
            "basic_ignored_override:band_h",
            "basic_ignored_override:font_scale",
            "basic_ignored_override:device_style",
            "basic_ignored_override:highlight_color",
        },
    )
    require_band_class(action_html, "band-top", "band-bottom")
    require_flags(action_result["flags"], {"basic_ignored_override:band_pos"})
    return (
        f"band_h={band_1:.3f}/{band_2:.3f}; headline_size={size_1}/{size_2}; "
        f"action_classes={sorted(frame_classes(action_html))}; action_flags={sorted(action_result['flags'])}; "
        f"flags2={sorted(result_2['flags'])}"
    )


def case_creative(work_dir: Path, brand_json: Path) -> str:
    _, basic_vars, _ = compose_case(work_dir, brand_json, OVERRIDE_FRAME, "creative_baseline_basic", "basic")
    result, vars_, _ = compose_case(work_dir, brand_json, OVERRIDE_FRAME, "creative_frame_2", "creative")
    action_result, _, action_html = compose_case(work_dir, brand_json, ACTION_BAND_FRAME, "creative_action_band", "creative")
    creative_band = band_h(vars_)
    creative_size = headline_size(vars_)
    basic_size = headline_size(basic_vars)
    if not math.isclose(creative_band, 0.42, rel_tol=0.0, abs_tol=1e-9):
        raise AssertionError(f"creative band_h did not honor override: {creative_band}")
    if math.isclose(creative_band, 0.25, rel_tol=0.0, abs_tol=0.02):
        raise AssertionError(f"creative band_h unexpectedly stayed basic-like: {creative_band}")
    if creative_size <= basic_size:
        raise AssertionError(f"creative headline-size did not grow: creative={creative_size}, basic={basic_size}")
    forbid_basic_ignored(result["flags"])
    require_band_class(action_html, "band-bottom", "band-top")
    forbid_basic_ignored(action_result["flags"])
    return (
        f"band_h={creative_band:.3f}; headline_size={creative_size} > basic {basic_size}; "
        f"action_classes={sorted(frame_classes(action_html))}; flags={sorted(result['flags'])}"
    )


def case_parity(work_dir: Path, brand_json: Path) -> str:
    manifest_path = work_dir / "manifest.basic.json"
    write_json(
        manifest_path,
        {
            "mode": "basic",
            "store": "apple",
            "device": "iphone69",
            "locale": "en",
            "style": "B",
            "variant": "T",
            "device_style": "phone",
            "layout": "band",
            "band_pos": "bottom",
            "frames": [OVERRIDE_FRAME],
        },
    )

    original_render_html = render_batch_module.render_html
    render_batch_module.render_html = lambda html_path, image_path, width, height: subprocess.CompletedProcess(
        args=["render_html_stub"],
        returncode=0,
        stdout="",
        stderr="",
    )
    try:
        summary = render_batch_module.render_batch(
            manifest_path=manifest_path,
            brand_json=brand_json,
            template_dir=TEMPLATE_DIR,
            ui_dir=UI_DIR,
            out_dir=work_dir / "batch-out",
            scratch=work_dir / "batch-scratch",
            validate=False,
            no_flatten=True,
        )
    finally:
        render_batch_module.render_html = original_render_html

    batch_frame = summary["frames"][0]
    if batch_frame["status"] != "completed":
        raise AssertionError(f"render_batch status={batch_frame['status']} errors={batch_frame.get('errors')}")
    batch_vars = css_vars(Path(batch_frame["html_path"]))

    frame_json = work_dir / "frame.override.json"
    cli_html = work_dir / "cli.html"
    write_json(frame_json, OVERRIDE_FRAME)
    cli = subprocess.run(
        [
            sys.executable,
            str(SCRIPT_DIR / "frame_compose.py"),
            "--brand-json",
            str(brand_json),
            "--template-dir",
            str(TEMPLATE_DIR),
            "--store",
            "apple",
            "--device",
            "iphone69",
            "--locale",
            "en",
            "--style",
            "B",
            "--mode",
            "basic",
            "--set-device-style",
            "phone",
            "--set-layout",
            "band",
            "--set-band-pos",
            "bottom",
            "--frame",
            str(frame_json),
            "--ui-dir",
            str(UI_DIR),
            "--out-html",
            str(cli_html),
            "--placeholder-ok",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
    )
    if cli.returncode != 0:
        raise AssertionError(cli.stderr.strip() or cli.stdout.strip())
    cli_result = json.loads(cli.stdout)
    cli_vars = css_vars(cli_html)

    batch_band = band_h(batch_vars)
    cli_band = band_h(cli_vars)
    batch_size = headline_size(batch_vars)
    cli_size = headline_size(cli_vars)
    require_band_class(Path(batch_frame["html_path"]), "band-bottom", "band-top")
    require_band_class(cli_html, "band-bottom", "band-top")
    if not math.isclose(batch_band, cli_band, rel_tol=0.0, abs_tol=1e-9):
        raise AssertionError(f"Path A/B band_h differs: render_batch={batch_band}, cli={cli_band}")
    if batch_size != cli_size:
        raise AssertionError(f"Path A/B headline-size differs: render_batch={batch_size}, cli={cli_size}")
    require_flags(
        cli_result["flags"],
        {
            "basic_ignored_override:band_h",
            "basic_ignored_override:font_scale",
            "basic_ignored_override:device_style",
            "basic_ignored_override:highlight_color",
        },
    )
    return f"render_batch vs CLI band_h={batch_band:.3f}/{cli_band:.3f}; headline_size={batch_size}/{cli_size}"


def case_kanji_profile(work_dir: Path, brand_json: Path) -> str:
    apple_html = work_dir / "kanji_profile_apple_th.html"
    apple_result = compose_html(
        brand_json=brand_json,
        template_dir=TEMPLATE_DIR,
        store="apple",
        device="iphone69",
        locale="th",
        style_key="kanji",
        frame={
            "order": 1,
            "role": "hook",
            "headline_pre": "ค้นหา",
            "headline": "คันจิ",
            "subcaption": "เรียนเร็วขึ้น",
            "app_image": None,
        },
        ui_dir=UI_DIR,
        out_html=apple_html,
        placeholder_ok=True,
        mode="creative",
    )
    apple_vars = css_vars(apple_html)

    play_html = work_dir / "kanji_profile_play_ne_np.html"
    play_result = compose_html(
        brand_json=brand_json,
        template_dir=TEMPLATE_DIR,
        store="play",
        device="phone",
        locale="ne-NP",
        style_key="kanji",
        frame={
            "order": 2,
            "role": "hook",
            "headline_pre": "कान्जी",
            "headline": "छिटो खोज्नुहोस्",
            "subcaption": "जापानी सिकाइ सजिलो",
            "app_image": None,
        },
        ui_dir=UI_DIR,
        out_html=play_html,
        placeholder_ok=True,
        mode="creative",
    )
    play_vars = css_vars(play_html)

    fallback_html = work_dir / "kanji_profile_fallback_fr.html"
    fallback_result = compose_html(
        brand_json=brand_json,
        template_dir=TEMPLATE_DIR,
        store="apple",
        device="iphone69",
        locale="fr-FR",
        style_key="kanji",
        frame={
            "order": 1,
            "role": "hook",
            "headline": "Fallback",
            "subcaption": "Old behavior",
            "highlight_color": "blue",
            "bg": "#DDE8FC",
            "app_image": None,
        },
        ui_dir=UI_DIR,
        out_html=fallback_html,
        placeholder_ok=True,
        mode="creative",
    )

    if apple_result.get("layout_profile") != {"style": "kanji", "language": "th", "store": "apple"}:
        raise AssertionError(f"apple layout_profile mismatch: {apple_result.get('layout_profile')}")
    if play_result.get("layout_profile") != {"style": "kanji", "language": "ne-NP", "store": "play"}:
        raise AssertionError(f"play layout_profile mismatch: {play_result.get('layout_profile')}")
    if not math.isclose(band_h(apple_vars), 0.26, rel_tol=0.0, abs_tol=1e-9):
        raise AssertionError(f"apple kanji band_h mismatch: {band_h(apple_vars)}")
    if not math.isclose(band_h(play_vars), 0.21, rel_tol=0.0, abs_tol=1e-9):
        raise AssertionError(f"play kanji band_h mismatch: {band_h(play_vars)}")
    if headline_size(apple_vars) != 117 or sub_size(apple_vars) != 78:
        raise AssertionError(f"apple kanji sizes mismatch: {headline_size(apple_vars)}/{sub_size(apple_vars)}")
    if headline_size(play_vars) != 81 or sub_size(play_vars) != 58:
        raise AssertionError(f"play kanji sizes mismatch: {headline_size(play_vars)}/{sub_size(play_vars)}")
    require_flags(
        apple_result["flags"],
        {
            "layout_profile:kanji:th:apple",
            "layout_profile_caption_size_locked",
            "kanji_profile_highlight_color:blue",
            "kanji_profile_bg:blue",
        },
    )
    require_flags(
        play_result["flags"],
        {
            "layout_profile:kanji:ne-NP:play",
            "layout_profile_caption_size_locked",
            "kanji_profile_highlight_color:pink",
            "kanji_profile_bg:pink",
        },
    )
    if fallback_result.get("layout_profile") is not None:
        raise AssertionError(f"fallback unexpectedly used profile: {fallback_result.get('layout_profile')}")
    if not math.isclose(float(fallback_result["band_h"]), 0.30, rel_tol=0.0, abs_tol=1e-9):
        raise AssertionError(f"fallback band_h did not keep old behavior: {fallback_result['band_h']}")

    return (
        f"apple_th band_h={band_h(apple_vars):.3f} size={headline_size(apple_vars)}/{sub_size(apple_vars)}; "
        f"play_ne-NP band_h={band_h(play_vars):.3f} size={headline_size(play_vars)}/{sub_size(play_vars)}; "
        f"fallback_fr band_h={fallback_result['band_h']:.3f}"
    )


def run_case(name: str, func: Callable[[Path, Path], str], work_dir: Path, brand_json: Path) -> bool:
    try:
        detail = func(work_dir, brand_json)
    except Exception as exc:
        print(f"FAIL {name}: {exc}")
        return False
    print(f"PASS {name}: {detail}")
    return True


def main() -> int:
    tmp_root = ROOT / "tmp"
    tmp_root.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="aso_mode_test_", dir=tmp_root) as temp_name:
        work_dir = Path(temp_name)
        brand_json = prepare_brand_json(work_dir)
        cases = [
            ("basic enforcement", case_basic),
            ("creative overrides", case_creative),
            ("render_batch/CLI parity", case_parity),
            ("kanji deterministic profile", case_kanji_profile),
        ]
        ok = True
        for name, func in cases:
            ok = run_case(name, func, work_dir, brand_json) and ok
    if ok:
        print("ALL PASS")
        return 0
    print("FAILED")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
