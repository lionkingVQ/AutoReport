from __future__ import annotations

import argparse
import json
import math
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from PIL import Image, ImageColor, ImageDraw, ImageFilter, ImageOps

from aso_utils import (
    apply_store_screenshot_layout,
    configure_stdout,
    print_json,
    read_json,
    repo_root,
    screenshot_layout,
    write_json,
)


HEX_RE = re.compile(r"^#(?:[0-9a-fA-F]{6})$")
SLOTS = {"auto", "left", "right"}
Y_SNAPS = {"auto", "top", "mid", "bottom"}

DEFAULT_CALLOUT = {
    "max_width_ratio": 0.38,
    "zoom_default": 1.35,
    "ring_padding_ratio": 0.02,
    "dim_opacity": 0.35,
    "vignette": 1,
    "connector_width_px": 3,
    "slot_default": "auto",
    "y_snap": "auto",
    "max_per_frame_basic": 1,
    "min_breakout_ratio": 0.08,
    "snap_area_cap": 6,
    "confidence_min": 0.6,
    "zoom_min_effective": 1.15,
}


@dataclass
class Box:
    x: float
    y: float
    w: float
    h: float

    @property
    def x2(self) -> float:
        return self.x + self.w

    @property
    def y2(self) -> float:
        return self.y + self.h

    @property
    def cx(self) -> float:
        return self.x + self.w / 2.0

    @property
    def cy(self) -> float:
        return self.y + self.h / 2.0

    def as_xyxy(self) -> tuple[int, int, int, int]:
        return (round(self.x), round(self.y), round(self.x2), round(self.y2))

    def as_xywh(self) -> list[int]:
        return [round(self.x), round(self.y), round(self.w), round(self.h)]

    def inflate(self, pad: float) -> "Box":
        return Box(self.x - pad, self.y - pad, self.w + pad * 2.0, self.h + pad * 2.0)

    def clamp_inside(self, outer: "Box") -> "Box":
        x0 = max(outer.x, self.x)
        y0 = max(outer.y, self.y)
        x1 = min(outer.x2, self.x2)
        y1 = min(outer.y2, self.y2)
        return Box(x0, y0, max(0.0, x1 - x0), max(0.0, y1 - y0))


@dataclass
class Placement:
    card: Box
    slot: str
    y_snap: str
    connector_points: tuple[tuple[float, float], tuple[float, float]]
    slot_flipped: bool = False
    y_adjusted: bool = False


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compose breakout UI callout cards on a rendered ASO frame.")
    parser.add_argument("--frame-png", required=True, type=Path, help="Already rendered frame PNG")
    parser.add_argument("--app-image", required=True, type=Path, help="Original app UI image used by frame_compose.py")
    parser.add_argument("--callout", required=True, help="JSON object or array from manifest/detect output")
    parser.add_argument("--geometry-json", required=True, type=Path, help="Sidecar from probe_frame_geometry.py")
    parser.add_argument("--brand-json", required=True, type=Path)
    parser.add_argument("--mode", required=True, choices=["basic", "creative"])
    parser.add_argument("--slot-override", choices=["auto", "left", "right"], default="auto")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--report", type=Path)
    return parser.parse_args()


def resolve_path(path: Path) -> Path:
    return path.resolve() if path.is_absolute() else (repo_root() / path).resolve()


def fail(message: str, code: int = 1) -> int:
    print(f"ERROR: {message}", file=sys.stderr)
    return code


def parse_callout(raw: str) -> Any:
    value = raw.strip()
    if value.startswith("@"):
        path = resolve_path(Path(value[1:]))
        value = path.read_text(encoding="utf-8-sig")
    elif not value.startswith(("{", "[")):
        maybe_path = resolve_path(Path(value))
        if maybe_path.is_file() and maybe_path.suffix.lower() == ".json":
            value = maybe_path.read_text(encoding="utf-8-sig")
    data = json.loads(value)
    if not isinstance(data, (dict, list)):
        raise ValueError("--callout must be a JSON object or array")
    return data


def validate_region(value: Any) -> tuple[float, float, float, float]:
    if not isinstance(value, list) or len(value) != 4:
        raise ValueError("callout.region must be an array of 4 fractions")
    try:
        x, y, w, h = (float(item) for item in value)
    except (TypeError, ValueError) as exc:
        raise ValueError("callout.region values must be numeric fractions") from exc
    if x < 0 or y < 0 or w <= 0 or h <= 0 or x + w > 1 or y + h > 1:
        raise ValueError("callout.region must stay inside 0-1 bounds")
    return x, y, w, h


def as_box(value: Any, name: str) -> Box:
    if not isinstance(value, list) or len(value) != 4:
        raise ValueError(f"{name} must be [x,y,w,h]")
    x, y, w, h = (float(item) for item in value)
    if w <= 0 or h <= 0:
        raise ValueError(f"{name} dimensions must be positive")
    return Box(x, y, w, h)


def parse_float(value: Any, default: float) -> float:
    try:
        parsed = float(value)
    except (TypeError, ValueError):
        return default
    return parsed if math.isfinite(parsed) else default


def parse_optional_float(value: Any) -> float | None:
    try:
        parsed = float(value)
    except (TypeError, ValueError):
        return None
    return parsed if math.isfinite(parsed) else None


def parse_int(value: Any, default: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def callout_params(brand: dict[str, Any], geometry: dict[str, Any], flags: list[str]) -> dict[str, Any]:
    store = geometry.get("store")
    effective_brand = apply_store_screenshot_layout(brand, str(store)) if store else brand
    layout = screenshot_layout(effective_brand)
    raw = layout.get("callout") if isinstance(layout.get("callout"), dict) else {}
    params: dict[str, Any] = dict(DEFAULT_CALLOUT)
    missing = False
    for key, default in DEFAULT_CALLOUT.items():
        if key in raw:
            params[key] = raw[key]
        else:
            missing = True
    if not raw or missing:
        flags.append("callout_params_default")

    params["max_width_ratio"] = parse_float(params.get("max_width_ratio"), DEFAULT_CALLOUT["max_width_ratio"])
    params["zoom_default"] = parse_float(params.get("zoom_default"), DEFAULT_CALLOUT["zoom_default"])
    params["ring_padding_ratio"] = parse_float(params.get("ring_padding_ratio"), DEFAULT_CALLOUT["ring_padding_ratio"])
    params["dim_opacity"] = parse_float(params.get("dim_opacity"), DEFAULT_CALLOUT["dim_opacity"])
    params["connector_width_px"] = parse_int(params.get("connector_width_px"), DEFAULT_CALLOUT["connector_width_px"])
    params["max_per_frame_basic"] = parse_int(params.get("max_per_frame_basic"), DEFAULT_CALLOUT["max_per_frame_basic"])
    params["min_breakout_ratio"] = parse_float(params.get("min_breakout_ratio"), DEFAULT_CALLOUT["min_breakout_ratio"])
    params["snap_area_cap"] = parse_float(params.get("snap_area_cap"), DEFAULT_CALLOUT["snap_area_cap"])
    params["confidence_min"] = parse_float(params.get("confidence_min"), DEFAULT_CALLOUT["confidence_min"])
    params["zoom_min_effective"] = parse_float(params.get("zoom_min_effective"), DEFAULT_CALLOUT["zoom_min_effective"])
    params["slot_default"] = str(params.get("slot_default") or "auto").strip().lower()
    if params["slot_default"] not in SLOTS:
        params["slot_default"] = "auto"
    params["y_snap"] = str(params.get("y_snap") or "auto").strip().lower()
    if params["y_snap"] not in Y_SNAPS:
        params["y_snap"] = "auto"
    params["vignette"] = bool(parse_int(params.get("vignette"), 1))
    return params


def resolve_accent(brand: dict[str, Any]) -> str:
    accent = str((brand.get("colors") or {}).get("accent") or "").strip()
    if not HEX_RE.match(accent):
        raise ValueError("brand.colors.accent must be a #RRGGBB color")
    return accent.upper()


def cover_transform(screen: Box, source_size: tuple[int, int]) -> dict[str, float]:
    src_w, src_h = source_size
    scale = max(screen.w / src_w, screen.h / src_h)
    rendered_w = src_w * scale
    rendered_h = src_h * scale
    return {
        "scale": scale,
        "rendered_w": rendered_w,
        "rendered_h": rendered_h,
        "offset_x": screen.x + (screen.w - rendered_w) / 2.0,
        "offset_y": screen.y,
    }


def map_region(region: tuple[float, float, float, float], source_size: tuple[int, int], transform: dict[str, float]) -> tuple[Box, tuple[int, int, int, int]]:
    src_w, src_h = source_size
    x, y, w, h = region
    source_box = (
        round(x * src_w),
        round(y * src_h),
        round((x + w) * src_w),
        round((y + h) * src_h),
    )
    mapped = Box(
        transform["offset_x"] + x * src_w * transform["scale"],
        transform["offset_y"] + y * src_h * transform["scale"],
        w * src_w * transform["scale"],
        h * src_h * transform["scale"],
    )
    return mapped, source_box


def rounded_mask(size: tuple[int, int], radius: int) -> Image.Image:
    mask = Image.new("L", size, 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), radius=radius, fill=255)
    return mask


def draw_rounded_outline(
    layer: Image.Image,
    box: Box,
    *,
    radius: int,
    color: tuple[int, int, int, int],
    width: int,
) -> None:
    draw = ImageDraw.Draw(layer)
    draw.rounded_rectangle(box.as_xyxy(), radius=radius, outline=color, width=width)


def apply_screen_dim(
    base: Image.Image,
    screen: Box,
    ring: Box,
    *,
    dim_opacity: float,
    vignette: bool,
    ring_radius: int,
) -> None:
    screen_box = screen.as_xyxy()
    if screen_box[2] <= screen_box[0] or screen_box[3] <= screen_box[1]:
        return
    sw, sh = screen_box[2] - screen_box[0], screen_box[3] - screen_box[1]
    alpha = Image.new("L", (sw, sh), max(0, min(255, round(dim_opacity * 255))))
    local_ring = (
        round(ring.x - screen.x),
        round(ring.y - screen.y),
        round(ring.x2 - screen.x),
        round(ring.y2 - screen.y),
    )
    mask_draw = ImageDraw.Draw(alpha)
    mask_draw.rounded_rectangle(local_ring, radius=ring_radius, fill=0)
    dim = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    dim.putalpha(alpha)
    base.alpha_composite(dim, dest=(screen_box[0], screen_box[1]))

    if not vignette:
        return
    vignette_alpha = Image.new("L", (sw, sh), 0)
    draw = ImageDraw.Draw(vignette_alpha)
    edge = max(12, round(min(sw, sh) * 0.08))
    max_alpha = max(0, min(80, round(dim_opacity * 120)))
    for i in range(edge):
        a = round(max_alpha * (1.0 - i / edge) ** 1.4)
        draw.rectangle((i, i, sw - 1 - i, sh - 1 - i), outline=a)
    vignette_alpha = vignette_alpha.filter(ImageFilter.GaussianBlur(radius=max(4, edge // 3)))
    mask_draw = ImageDraw.Draw(vignette_alpha)
    mask_draw.rounded_rectangle(local_ring, radius=ring_radius, fill=0)
    vignette_layer = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    vignette_layer.putalpha(vignette_alpha)
    base.alpha_composite(vignette_layer, dest=(screen_box[0], screen_box[1]))


def make_card(
    app_image: Image.Image,
    source_box: tuple[int, int, int, int],
    mapped: Box,
    requested_zoom: float,
    max_width: float,
    flags: list[str],
) -> tuple[Image.Image, float]:
    crop = app_image.crop(source_box).convert("RGBA")
    native_cap_w = crop.width / max(1.0, mapped.w)
    native_cap_h = crop.height / max(1.0, mapped.h)
    width_cap = max_width / max(1.0, mapped.w)
    zoom_effective = min(requested_zoom, native_cap_w, native_cap_h, width_cap)
    if zoom_effective < requested_zoom:
        if math.isclose(zoom_effective, native_cap_w, rel_tol=1e-4) or math.isclose(zoom_effective, native_cap_h, rel_tol=1e-4):
            flags.append(f"zoom_capped_native:{zoom_effective:.2f}")
        if math.isclose(zoom_effective, width_cap, rel_tol=1e-4):
            flags.append(f"zoom_capped_max_width:{zoom_effective:.2f}")
    zoom_effective = max(0.01, zoom_effective)
    target_size = (
        max(1, round(mapped.w * zoom_effective)),
        max(1, round(mapped.h * zoom_effective)),
    )
    resized = crop.resize(target_size, Image.Resampling.LANCZOS)
    border = max(3, round(min(target_size) * 0.045))
    bordered = ImageOps.expand(resized, border=border, fill=(255, 255, 255, 255))
    radius = max(8, round(min(bordered.size) * 0.16))
    mask = rounded_mask(bordered.size, radius)
    card = Image.new("RGBA", bordered.size, (0, 0, 0, 0))
    card.paste(bordered, (0, 0), mask)
    return card, zoom_effective


def intersects(a: Box, b: Box, pad: float = 0.0) -> bool:
    return not (a.x2 <= b.x + pad or b.x2 <= a.x + pad or a.y2 <= b.y + pad or b.y2 <= a.y + pad)


def safezone_ok(box: Box, canvas: tuple[int, int], safe: float) -> bool:
    w, h = canvas
    return box.x >= safe and box.y >= safe and box.x2 <= w - safe and box.y2 <= h - safe


def y_for_snap(
    level: str,
    canvas_h: int,
    safe: float,
    card_h: int,
    zone: tuple[float, float] | None = None,
) -> float:
    if zone is None:
        top = safe
        bottom_edge = canvas_h - safe
    else:
        top = max(safe, zone[0])
        bottom_edge = min(canvas_h - safe, zone[1])
    bottom = bottom_edge - card_h
    if bottom < top:
        return max(0.0, (canvas_h - card_h) / 2.0)
    if level == "top":
        return top
    if level == "bottom":
        return bottom
    return top + (bottom - top) / 2.0


def connector_for(card: Box, ring: Box, slot: str) -> tuple[tuple[float, float], tuple[float, float]]:
    if slot == "left":
        return (card.x2, card.cy), (ring.x, ring.cy)
    return (card.x, card.cy), (ring.x2, ring.cy)


def connector_bbox(points: tuple[tuple[float, float], tuple[float, float]], width: int) -> Box:
    (x0, y0), (x1, y1) = points
    pad = max(1, width)
    return Box(min(x0, x1) - pad, min(y0, y1) - pad, abs(x1 - x0) + pad * 2, abs(y1 - y0) + pad * 2)


def slot_x(slot: str, card_w: int, canvas_w: int, safe: float) -> float:
    return safe if slot == "left" else canvas_w - safe - card_w


def choose_initial_slot(entry: dict[str, Any], params: dict[str, Any], slot_override: str, ring: Box, screen: Box) -> str:
    if slot_override in {"left", "right"}:
        return slot_override
    entry_slot = str(entry.get("slot") or "").strip().lower()
    if entry_slot in {"left", "right"}:
        return entry_slot
    default_slot = str(params.get("slot_default") or "auto").strip().lower()
    if default_slot in {"left", "right"}:
        return default_slot
    return "left" if ring.cx < screen.cx else "right"


def choose_initial_y(
    entry: dict[str, Any],
    params: dict[str, Any],
    ring: Box,
    canvas_h: int,
    safe: float,
    card_h: int,
    zone: tuple[float, float] | None,
) -> str:
    raw = str(entry.get("y_snap") or params.get("y_snap") or "auto").strip().lower()
    if raw in {"top", "mid", "bottom"}:
        return raw
    levels = ["top", "mid", "bottom"]
    return min(
        levels,
        key=lambda level: abs((y_for_snap(level, canvas_h, safe, card_h, zone) + card_h / 2.0) - ring.cy),
    )


def choose_placement(
    *,
    entry: dict[str, Any],
    params: dict[str, Any],
    slot_override: str,
    ring: Box,
    screen: Box,
    device: Box,
    band: Box,
    card_size: tuple[int, int],
    canvas_size: tuple[int, int],
    connector_width: int,
    flags: list[str],
) -> Placement:
    canvas_w, canvas_h = canvas_size
    safe = canvas_w * 0.05
    card_w, card_h = card_size
    initial_slot = choose_initial_slot(entry, params, slot_override, ring, screen)
    explicit_y = str(entry.get("y_snap") or params.get("y_snap") or "auto").strip().lower() in {"top", "mid", "bottom"}
    auto_zone = None
    if not explicit_y:
        zone_top = device.y + safe * 0.25
        zone_bottom = device.y2 - safe * 0.25
        if zone_bottom - zone_top >= card_h:
            auto_zone = (zone_top, zone_bottom)
    initial_y = choose_initial_y(entry, params, ring, canvas_h, safe, card_h, auto_zone)
    levels = [initial_y] + [level for level in ("top", "mid", "bottom") if level != initial_y]
    slots = [initial_slot, "right" if initial_slot == "left" else "left"]

    first_candidate: Placement | None = None
    ring_safe_pad = max(6.0, connector_width * 2.0)
    for slot_index, slot in enumerate(slots):
        x = slot_x(slot, card_w, canvas_w, safe)
        for level in levels:
            y = y_for_snap(level, canvas_h, safe, card_h, None if explicit_y else auto_zone)
            card = Box(x, y, card_w, card_h)
            points = connector_for(card, ring, slot)
            placement = Placement(
                card=card,
                slot=slot,
                y_snap=level,
                connector_points=points,
                slot_flipped=slot_index > 0,
                y_adjusted=level != initial_y,
            )
            if first_candidate is None:
                first_candidate = placement
            over_ring = intersects(card, ring, pad=-ring_safe_pad)
            over_band = intersects(card, band)
            connector_over_band = intersects(connector_bbox(points, connector_width), band)
            if explicit_y:
                if not over_ring:
                    return placement
            elif not over_ring and not over_band and not connector_over_band:
                return placement
    return first_candidate if first_candidate is not None else Placement(
        card=Box(safe, safe, card_w, card_h),
        slot=initial_slot,
        y_snap=initial_y,
        connector_points=connector_for(Box(safe, safe, card_w, card_h), ring, initial_slot),
    )


def draw_shadow(base: Image.Image, card: Image.Image, box: Box) -> None:
    mask = card.getchannel("A")
    shadow = Image.new("RGBA", base.size, (0, 0, 0, 0))
    shadow_alpha = Image.new("L", card.size, 90)
    shadow_alpha = ImageChops_multiply(shadow_alpha, mask)
    shadow_card = Image.new("RGBA", card.size, (0, 0, 0, 0))
    shadow_card.putalpha(shadow_alpha)
    offset = max(8, round(base.height * 0.008))
    shadow.alpha_composite(shadow_card, dest=(round(box.x), round(box.y + offset)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=max(14, round(min(base.size) * 0.025))))
    base.alpha_composite(shadow)


def ImageChops_multiply(a: Image.Image, b: Image.Image) -> Image.Image:
    from PIL import ImageChops

    return ImageChops.multiply(a, b)


def draw_connector_and_ring(
    base: Image.Image,
    ring: Box,
    placement: Placement,
    *,
    accent: str,
    connector_width: int,
    ring_radius: int,
) -> None:
    rgb = ImageColor.getrgb(accent)
    overlay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    p0, p1 = placement.connector_points
    draw.line((p0[0], p0[1], p1[0], p1[1]), fill=(*rgb, 230), width=connector_width)
    notch = max(4, connector_width * 2)
    draw.ellipse((p0[0] - notch, p0[1] - notch, p0[0] + notch, p0[1] + notch), fill=(*rgb, 230))
    draw_rounded_outline(overlay, ring, radius=ring_radius, color=(255, 255, 255, 245), width=max(3, connector_width + 1))
    draw_rounded_outline(overlay, ring, radius=ring_radius, color=(*rgb, 245), width=max(2, connector_width))
    base.alpha_composite(overlay)


def compose_one(
    *,
    base: Image.Image,
    app_image: Image.Image,
    entry: dict[str, Any],
    geometry: dict[str, Any],
    brand: dict[str, Any],
    params: dict[str, Any],
    slot_override: str,
    inherited_flags: list[str],
) -> dict[str, Any]:
    local_flags: list[str] = []
    region = validate_region(entry.get("region"))
    screen = as_box(geometry.get("screen_rect"), "geometry.screen_rect")
    device = as_box(geometry.get("device_rect"), "geometry.device_rect")
    band = as_box(geometry.get("band_rect"), "geometry.band_rect")
    screen_radius = parse_int(geometry.get("screen_radius_px"), 0)
    transform = cover_transform(screen, app_image.size)
    mapped, source_box = map_region(region, app_image.size, transform)
    mapped = mapped.clamp_inside(screen)
    ring_pad = max(4.0, min(screen.w, screen.h) * params["ring_padding_ratio"])
    ring = mapped.inflate(ring_pad).clamp_inside(screen)
    ring_radius_override = parse_optional_float(entry.get("ring_radius_px"))
    if ring_radius_override is not None and ring_radius_override >= 0:
        ring_radius = max(0, round(ring_radius_override))
    else:
        ring_radius = max(6, min(round(min(ring.w, ring.h) * 0.35), max(6, round(screen_radius * 0.45))))

    requested_zoom = parse_float(entry.get("zoom"), params["zoom_default"])
    card, zoom_effective = make_card(
        app_image,
        source_box,
        mapped,
        requested_zoom,
        max_width=base.width * params["max_width_ratio"],
        flags=local_flags,
    )
    connector_width = max(1, parse_int(params["connector_width_px"], 3))
    placement = choose_placement(
        entry=entry,
        params=params,
        slot_override=slot_override,
        ring=ring,
        screen=screen,
        device=device,
        band=band,
        card_size=card.size,
        canvas_size=base.size,
        connector_width=connector_width,
        flags=local_flags,
    )
    if placement.y_adjusted:
        local_flags.append(f"y_snap_adjusted:{placement.y_snap}")
    if placement.slot_flipped:
        local_flags.append(f"slot_flipped:{placement.slot}")

    apply_screen_dim(
        base,
        screen,
        ring,
        dim_opacity=params["dim_opacity"],
        vignette=bool(params["vignette"]),
        ring_radius=ring_radius,
    )
    draw_connector_and_ring(
        base,
        ring,
        placement,
        accent=resolve_accent(brand),
        connector_width=connector_width,
        ring_radius=ring_radius,
    )
    draw_shadow(base, card, placement.card)
    base.alpha_composite(card, dest=(round(placement.card.x), round(placement.card.y)))

    connector_box = connector_bbox(placement.connector_points, connector_width)
    safe = base.width * 0.05
    if placement.slot == "left":
        breakout_out_px = max(0, round(max(0.0, min(placement.card.x2, device.x) - placement.card.x)))
    else:
        breakout_out_px = max(0, round(max(0.0, placement.card.x2 - max(placement.card.x, device.x2))))
    checks = {
        "card_within_safezone": safezone_ok(placement.card, base.size, safe),
        "card_not_over_band": not intersects(placement.card, band),
        "card_not_over_ring": not intersects(placement.card, ring),
        "connector_not_cross_band": not intersects(connector_box, band),
        "zoom_effective_ok": zoom_effective >= params["zoom_min_effective"],
        "detect_confidence_ok": None,
        "single_callout_basic": True,
    }
    if "confidence" in entry:
        confidence = parse_float(entry.get("confidence"), 0.0)
        checks["detect_confidence_ok"] = confidence >= params["confidence_min"]
        if not checks["detect_confidence_ok"]:
            local_flags.append(f"detect_confidence_low:{confidence:.2f}")
    if breakout_out_px < params["min_breakout_ratio"] * base.width:
        local_flags.append(f"callout_slot_tight:{breakout_out_px}")
    if not checks["card_within_safezone"]:
        local_flags.append("card_safezone_fail")
    if not checks["card_not_over_band"]:
        local_flags.append("card_over_band")
    if not checks["card_not_over_ring"]:
        local_flags.append("card_over_ring")
    if not checks["connector_not_cross_band"]:
        local_flags.append("connector_cross_band")
    if not checks["zoom_effective_ok"]:
        local_flags.append(f"zoom_effective_below_min:{zoom_effective:.2f}")

    all_flags = inherited_flags + local_flags + [str(flag) for flag in entry.get("flags", []) if isinstance(flag, str)]
    return {
        "ok": all(value is True or value is None for value in checks.values()),
        "checks": checks,
        "flags": all_flags,
        "boxes": {
            "card": placement.card.as_xywh(),
            "ring": ring.as_xywh(),
            "connector_bbox": connector_box.as_xywh(),
            "screen_rect": screen.as_xywh(),
            "band_rect": band.as_xywh(),
        },
        "breakout_out_px": breakout_out_px,
        "ring_radius_px": ring_radius,
        "slot": placement.slot,
        "y_snap": placement.y_snap,
        "zoom_effective": round(zoom_effective, 3),
        "detect": {
            "confidence": entry.get("confidence"),
            "method": entry.get("method"),
            "anchor_matched": entry.get("anchor_matched"),
        },
    }


def aggregate_reports(reports: list[dict[str, Any]], mode: str, basic_single_ok: bool) -> dict[str, Any]:
    if not reports:
        return {"ok": False, "checks": {}, "flags": ["callout_missing"], "boxes": {}}
    keys = list(reports[0]["checks"].keys())
    checks: dict[str, Any] = {}
    for key in keys:
        values = [report["checks"].get(key) for report in reports]
        if all(value is None for value in values):
            checks[key] = None
        else:
            checks[key] = all(value is True or value is None for value in values)
    checks["single_callout_basic"] = basic_single_ok
    flags: list[str] = []
    for report in reports:
        flags.extend(report.get("flags", []))
    if not basic_single_ok:
        flags.append("basic_ignored_override:callout_multi")
    first = reports[0]
    ok = all(value is True or value is None for value in checks.values())
    result = {
        "ok": ok,
        "checks": checks,
        "flags": flags,
        "boxes": first["boxes"],
        "breakout_out_px": first["breakout_out_px"],
        "ring_radius_px": first.get("ring_radius_px"),
        "slot": first["slot"],
        "y_snap": first["y_snap"],
        "zoom_effective": first["zoom_effective"],
        "detect": first.get("detect"),
    }
    if len(reports) > 1 or mode == "creative":
        result["callouts"] = reports
    return result


def main() -> int:
    configure_stdout()
    args = parse_args()
    try:
        frame_png = resolve_path(args.frame_png)
        app_image_path = resolve_path(args.app_image)
        geometry_json = resolve_path(args.geometry_json)
        brand_json = resolve_path(args.brand_json)
        out = resolve_path(args.out)
        report_path = resolve_path(args.report) if args.report else None
        for path, label in (
            (frame_png, "--frame-png"),
            (app_image_path, "--app-image"),
            (geometry_json, "--geometry-json"),
            (brand_json, "--brand-json"),
        ):
            if not path.is_file():
                return fail(f"{label} does not exist: {path}", 2)
        callout_raw = parse_callout(args.callout)
        entries = callout_raw if isinstance(callout_raw, list) else [callout_raw]
        if not entries or not all(isinstance(entry, dict) for entry in entries):
            return fail("--callout must include at least one object", 1)
        inherited_flags: list[str] = []
        basic_single_ok = True
        if args.mode == "basic" and len(entries) > 1:
            entries = entries[:1]
            basic_single_ok = False
            inherited_flags.append("basic_ignored_override:callout_multi")
        elif args.mode == "creative":
            pass

        geometry = read_json(geometry_json)
        brand = read_json(brand_json)
        params = callout_params(brand, geometry, inherited_flags)
        with Image.open(frame_png) as frame_file:
            base = ImageOps.exif_transpose(frame_file).convert("RGBA")
        with Image.open(app_image_path) as app_file:
            app_image = ImageOps.exif_transpose(app_file).convert("RGB")

        frame_size = geometry.get("frame_size")
        if isinstance(frame_size, list) and len(frame_size) == 2:
            expected = (int(frame_size[0]), int(frame_size[1]))
            if base.size != expected:
                raise ValueError(f"Frame PNG size {base.size} does not match geometry.frame_size {expected}")

        reports: list[dict[str, Any]] = []
        for entry in entries:
            reports.append(
                compose_one(
                    base=base,
                    app_image=app_image,
                    entry=entry,
                    geometry=geometry,
                    brand=brand,
                    params=params,
                    slot_override=args.slot_override,
                    inherited_flags=inherited_flags,
                )
            )
        out.parent.mkdir(parents=True, exist_ok=True)
        base.save(out)
        report = aggregate_reports(reports, args.mode, basic_single_ok)
        if report_path is not None:
            write_json(report_path, report)
        print_json(report)
        return 0
    except Exception as exc:
        return fail(str(exc), 1)


if __name__ == "__main__":
    raise SystemExit(main())
