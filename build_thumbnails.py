"""
Build professional TPT product thumbnails using Pillow.
Creates:
1. Main product cover (1:1 square for TPT listing, 1200x1200)
2. Wide preview banner (16:9 for TPT preview, 1920x1080)

Design approach: Bold color blocking + strong typography + geometric accents.
This matches what top-selling TPT products use.
"""
from PIL import Image, ImageDraw, ImageFont
import os
from pathlib import Path

from image_paths import paths_for_root
from product import PRODUCT, PRODUCT_ROOT


def hex_to_rgb_tuple(h: str) -> tuple[int, int, int]:
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


OUTPUT_DIR = str(PRODUCT.output_dir)

# Derive RGB tuples from PRODUCT.colors. The spec uses semantic hex keys;
# we map them 1:1 to the original tuple constants below. "near_white" has no
# spec equivalent and stays as a derived neutral. "white" comes from
# spec["colors"]["bg_white"] for parity with build_pdfs.WHITE.
COLORS = {
    "bg_dark":       hex_to_rgb_tuple(PRODUCT.colors["primary_dark"]),
    "primary":       hex_to_rgb_tuple(PRODUCT.colors["primary"]),
    "primary_light": hex_to_rgb_tuple(PRODUCT.colors["primary_light"]),
    "accent":        hex_to_rgb_tuple(PRODUCT.colors["accent"]),
    "accent2":       hex_to_rgb_tuple(PRODUCT.colors["accent2"]),
    "success":       hex_to_rgb_tuple(PRODUCT.colors["success"]),
    "purple":        hex_to_rgb_tuple(PRODUCT.colors["room1"]),
    "white":         hex_to_rgb_tuple(PRODUCT.colors["bg_white"]),
    "near_white":    (245, 245, 245),
    "dark":          hex_to_rgb_tuple(PRODUCT.colors["text_dark"]),
    "room1":         hex_to_rgb_tuple(PRODUCT.colors["room1"]),
    "room2":         hex_to_rgb_tuple(PRODUCT.colors["room2"]),
    "room3":         hex_to_rgb_tuple(PRODUCT.colors["room3"]),
    "room4":         hex_to_rgb_tuple(PRODUCT.colors["room4"]),
}
for _room_key, _room_hex in PRODUCT.colors.items():
    if isinstance(_room_key, str) and _room_key.startswith("room") and _room_key not in COLORS:
        COLORS[_room_key] = hex_to_rgb_tuple(_room_hex)

# Two-line title derived from PRODUCT.subtitle: split words in half, uppercase top/bottom halves.
_title_words = PRODUCT.subtitle.upper().split()
_mid = len(_title_words) // 2 or 1
TITLE_TOP = " ".join(_title_words[:_mid])
TITLE_BOTTOM = " ".join(_title_words[_mid:])


def get_font(size, bold=False):
    """Get a font, falling back gracefully."""
    font_paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf" if bold else "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
    ]
    for path in font_paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_rounded_rect(draw, xy, radius, fill):
    """Draw a rounded rectangle."""
    x1, y1, x2, y2 = xy
    draw.rectangle([x1 + radius, y1, x2 - radius, y2], fill=fill)
    draw.rectangle([x1, y1 + radius, x2, y2 - radius], fill=fill)
    draw.pieslice([x1, y1, x1 + 2*radius, y1 + 2*radius], 180, 270, fill=fill)
    draw.pieslice([x2 - 2*radius, y1, x2, y1 + 2*radius], 270, 360, fill=fill)
    draw.pieslice([x1, y2 - 2*radius, x1 + 2*radius, y2], 90, 180, fill=fill)
    draw.pieslice([x2 - 2*radius, y2 - 2*radius, x2, y2], 0, 90, fill=fill)


def draw_gradient_rect(img, xy, color_top, color_bottom):
    """Draw a vertical gradient rectangle."""
    x1, y1, x2, y2 = xy
    draw = ImageDraw.Draw(img)
    height = y2 - y1
    for i in range(height):
        ratio = i / height
        r = int(color_top[0] + (color_bottom[0] - color_top[0]) * ratio)
        g = int(color_top[1] + (color_bottom[1] - color_top[1]) * ratio)
        b = int(color_top[2] + (color_bottom[2] - color_top[2]) * ratio)
        draw.line([(x1, y1 + i), (x2, y1 + i)], fill=(r, g, b))


def draw_centered_text(draw, text, y, font, fill, width):
    """Draw text centered horizontally."""
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    x = (width - text_width) // 2
    draw.text((x, y), text, font=font, fill=fill)


def accepted_hero_path() -> Path | None:
    path = paths_for_root(PRODUCT_ROOT)["accepted_hero"]
    return path if path.exists() else None


def _fit_cover(
    img: Image.Image,
    size: tuple[int, int],
    *,
    v_align: str = "center",
) -> Image.Image:
    """Scale+crop to fill size. v_align: center|top|bottom."""
    tw, th = size
    sw, sh = img.size
    scale = max(tw / sw, th / sh)
    nw, nh = int(sw * scale), int(sh * scale)
    resized = img.resize((nw, nh), Image.LANCZOS)
    left = (nw - tw) // 2
    if v_align == "top":
        top = 0
    elif v_align == "bottom":
        top = nh - th
    else:
        top = (nh - th) // 2
    return resized.crop((left, top, left + tw, top + th))


def _draw_bottom_scrim(img: Image.Image, band_height: int, top_alpha: int = 20, bottom_alpha: int = 200) -> None:
    """Darken only the lower band so title text stays readable."""
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    w, h = img.size
    y0 = max(h - band_height, 0)
    for i, y in enumerate(range(y0, h)):
        ratio = i / max(band_height - 1, 1)
        a = int(top_alpha + (bottom_alpha - top_alpha) * ratio)
        draw.line([(0, y), (w, y)], fill=(0, 0, 0, a))
    base = img.convert("RGBA")
    composed = Image.alpha_composite(base, overlay)
    img.paste(composed.convert("RGB"))


def _hero_title_lines() -> tuple[str, str]:
    """Prefer short_title for hero overlays so more art stays visible."""
    short = " ".join(str(PRODUCT.short_title or "").upper().split())
    if short:
        words = short.split()
        mid = len(words) // 2 or 1
        return " ".join(words[:mid]), " ".join(words[mid:])
    return TITLE_TOP, TITLE_BOTTOM


def composite_square_from_hero(hero: Image.Image) -> Image.Image:
    w, h = 1200, 1200
    img = _fit_cover(hero.convert("RGB"), (w, h))
    band = 230
    _draw_bottom_scrim(img, band_height=band, top_alpha=0, bottom_alpha=210)
    draw = ImageDraw.Draw(img)

    draw.rectangle([0, 0, w, 8], fill=COLORS["accent"])

    title_a, title_b = _hero_title_lines()
    y = h - band + 16

    # Compact ESCAPE ROOM chip, grade line, then title
    chip_w = 360
    draw_rounded_rect(draw, [w // 2 - chip_w // 2, y, w // 2 + chip_w // 2, y + 48], 10, COLORS["accent"])
    draw_centered_text(draw, "ESCAPE ROOM", y + 8, get_font(28, bold=True), COLORS["white"], w)

    grade_line = f"{PRODUCT.grade} {PRODUCT.subject}"
    draw_centered_text(draw, grade_line, y + 58, get_font(26, bold=False), COLORS["near_white"], w)

    draw_centered_text(draw, title_a, y + 95, get_font(46, bold=True), COLORS["white"], w)
    if title_b:
        draw_centered_text(draw, title_b, y + 148, get_font(46, bold=True), COLORS["accent"], w)

    draw.rectangle([0, h - 8, w, h], fill=COLORS["accent"])
    return img


def composite_wide_from_hero(hero: Image.Image) -> Image.Image:
    w, h = 1920, 1080
    # Top-align so kids' heads aren't cropped when squashing square → 16:9
    img = _fit_cover(hero.convert("RGB"), (w, h), v_align="top")
    band = 210
    _draw_bottom_scrim(img, band_height=band, top_alpha=0, bottom_alpha=200)
    draw = ImageDraw.Draw(img)

    draw.rectangle([0, 0, w, 8], fill=COLORS["accent"])

    title_a, title_b = _hero_title_lines()
    title = f"{title_a} {title_b}".strip()
    y = h - band + 24

    draw_rounded_rect(draw, [60, y, 380, y + 48], 10, COLORS["accent"])
    draw.text((85, y + 8), "ESCAPE ROOM", font=get_font(28, bold=True), fill=COLORS["white"])
    draw.text(
        (60, y + 58),
        f"{PRODUCT.grade} {PRODUCT.subject}",
        font=get_font(26, bold=False),
        fill=COLORS["near_white"],
    )
    draw.text((60, y + 100), title, font=get_font(48, bold=True), fill=COLORS["white"])

    draw.rectangle([0, h - 8, w, h], fill=COLORS["accent"])
    return img


def _warn_staging_unaccepted() -> None:
    p = paths_for_root(PRODUCT_ROOT)
    if p["staging_hero"].exists() and not p["accepted_hero"].exists():
        print(
            "WARNING: staging hero exists but not accepted — using color-block. "
            "Run: python3 build_images.py --accept-images"
        )


def draw_science_decorations(draw, w, h, alpha_img=None):
    """Draw decorative science-themed geometric elements."""
    # Hexagons (molecules), circles (atoms), triangles (beakers)
    # Using simple geometric shapes for a modern look
    
    # Top-right decorative circles (atom-like)
    for r, color, pos in [
        (40, (*COLORS["room1"], 60), (w - 120, 80)),
        (25, (*COLORS["room2"], 50), (w - 60, 140)),
        (35, (*COLORS["room4"], 55), (w - 160, 160)),
        (20, (*COLORS["accent"], 45), (w - 80, 50)),
    ]:
        if alpha_img:
            overlay = Image.new('RGBA', alpha_img.size, (0, 0, 0, 0))
            odraw = ImageDraw.Draw(overlay)
            odraw.ellipse([pos[0]-r, pos[1]-r, pos[0]+r, pos[1]+r], fill=color)
            alpha_img.paste(Image.alpha_composite(Image.new('RGBA', alpha_img.size, (0,0,0,0)), overlay), (0, 0), overlay)
        else:
            draw.ellipse([pos[0]-r, pos[1]-r, pos[0]+r, pos[1]+r], fill=color[:3])

    # Bottom-left decorative circles
    for r, color, pos in [
        (45, (*COLORS["room3"], 50), (100, h - 130)),
        (30, (*COLORS["room1"], 45), (50, h - 80)),
        (20, (*COLORS["success"], 55), (160, h - 70)),
    ]:
        if alpha_img:
            overlay = Image.new('RGBA', alpha_img.size, (0, 0, 0, 0))
            odraw = ImageDraw.Draw(overlay)
            odraw.ellipse([pos[0]-r, pos[1]-r, pos[0]+r, pos[1]+r], fill=color)
            alpha_img.paste(Image.alpha_composite(Image.new('RGBA', alpha_img.size, (0,0,0,0)), overlay), (0, 0), overlay)
        else:
            draw.ellipse([pos[0]-r, pos[1]-r, pos[0]+r, pos[1]+r], fill=color[:3])


def domain_strip_layout(
    n_rooms: int,
    width: int = 1200,
    edge: int = 40,
) -> list[tuple[int, int]]:
    """Return (x, box_w) for each domain chip. The row stays inside [0, width]."""
    n = int(n_rooms)
    if n < 1:
        return []
    gap = 30 if n <= 4 else 16
    if n <= 1:
        box_w = 420
    elif n <= 4:
        box_w = 240
    else:
        usable = width - 2 * edge
        box_w = (usable - gap * (n - 1)) // n
    total = box_w * n + gap * (n - 1)
    start_x = (width - total) // 2
    if start_x < 0 or start_x + total > width:
        gap = 12
        usable = width - 2 * edge
        box_w = max(1, (usable - gap * (n - 1)) // n)
        total = box_w * n + gap * (n - 1)
        start_x = max(0, (width - total) // 2)
    return [(start_x + i * (box_w + gap), box_w) for i in range(n)]


def wide_room_card_boxes(
    n_rooms: int,
    right_x: int,
    card_w: int = 380,
) -> list[tuple[int, int, int, int]]:
    """Return (x, y, w, h) for each room card on the wide banner.

    More than four rooms uses shorter cards so the last row clears the watermark.
    """
    n = int(n_rooms)
    cols = 2
    if n > 4:
        card_h = 118
        row_gap = 10
        col_gap = 12
    else:
        card_h = 200
        row_gap = 20
        col_gap = 15
    cw = card_w // 2
    boxes = []
    for i in range(n):
        row = i // cols
        col = i % cols
        cx = right_x + col * (cw + col_gap)
        cy = 50 + row * (card_h + row_gap)
        boxes.append((cx, cy, cw, card_h))
    return boxes


def wide_watermark_y(n_rooms: int, card_boxes: list[tuple[int, int, int, int]]) -> int:
    """Y of the TEST PREP watermark. Four-room banners keep the original 520."""
    if int(n_rooms) <= 4 or not card_boxes:
        return 520
    cards_bottom = max(y + h for _, y, _, h in card_boxes)
    return cards_bottom + 8


def build_square_cover():
    """Build the main 1200x1200 TPT product cover."""
    hero_path = accepted_hero_path()
    if hero_path is not None:
        with Image.open(hero_path) as hero:
            img = composite_square_from_hero(hero)
        out = str(PRODUCT.output_path("thumbnail_square"))
        img.save(out, quality=95)
        print(f"Saved (hero composite): {out}")
        return img

    w, h = 1200, 1200
    img = Image.new('RGB', (w, h), COLORS["bg_dark"])
    draw = ImageDraw.Draw(img)

    # Background gradient
    draw_gradient_rect(img, (0, 0, w, h), COLORS["bg_dark"], (15, 35, 50))

    # Decorative elements
    draw_science_decorations(draw, w, h)

    # Top accent bar
    draw.rectangle([0, 0, w, 12], fill=COLORS["accent"])

    # "ESCAPE ROOM" banner at top
    banner_y = 50
    draw.rectangle([0, banner_y, w, banner_y + 80], fill=COLORS["accent"])
    font_banner = get_font(42, bold=True)
    draw_centered_text(draw, "ESCAPE ROOM", banner_y + 15, font_banner, COLORS["white"], w)

    # Small text under banner
    font_small_tag = get_font(22, bold=False)
    draw_centered_text(draw, "DIGITAL  +  PRINTABLE", banner_y + 90, font_small_tag, COLORS["primary_light"], w)

    # Main title block - with background
    title_y = 220
    draw_rounded_rect(draw, [60, title_y, w - 60, title_y + 230], 20, COLORS["primary"])
    
    font_title1 = get_font(52, bold=True)
    font_title2 = get_font(44, bold=True)
    draw_centered_text(draw, TITLE_TOP, title_y + 25, font_title1, COLORS["white"], w)
    draw_centered_text(draw, TITLE_BOTTOM, title_y + 90, font_title1, COLORS["white"], w)
    
    # Subtitle in title block
    font_sub = get_font(26, bold=False)
    draw_centered_text(draw, f"{PRODUCT.grade} {PRODUCT.standards_framework} Test Prep Review", title_y + 165, font_sub, COLORS["near_white"], w)

    # Domain strip
    strip_y = 490
    draw.rectangle([0, strip_y, w, strip_y + 70], fill=(*COLORS["dark"], ))
    
    n_rooms = max(1, len(PRODUCT.rooms))
    n_challenges = sum(len(r.get("challenges") or []) for r in PRODUCT.rooms)

    font_domain = get_font(22, bold=True)
    strip_boxes = domain_strip_layout(n_rooms, width=w)

    for room, (x, box_w) in zip(PRODUCT.rooms, strip_boxes):
        color = COLORS.get(room["color"], COLORS["primary"])
        draw_rounded_rect(draw, [x, strip_y + 10, x + box_w, strip_y + 58], 8, color)
        draw_centered_text(draw, room["domain_label"], strip_y + 18, font_domain, COLORS["white"], x * 2 + box_w)

    # Feature badges
    badge_y = 600
    room_badge = "1 Mini-Room" if n_rooms == 1 else f"{n_rooms} Themed Rooms"
    badges = [
        (f"{n_challenges} Rigorous Questions", COLORS["success"]),
        (room_badge, COLORS["primary"]),
        ("Answer Key Included", COLORS["accent"]),
    ]
    font_badge = get_font(24, bold=True)
    badge_w = 340
    total_badge = badge_w * 3 + 25 * 2
    start_bx = (w - total_badge) // 2
    
    for i, (text, color) in enumerate(badges):
        x = start_bx + i * (badge_w + 25)
        draw_rounded_rect(draw, [x, badge_y, x + badge_w, badge_y + 50], 10, color)
        draw_centered_text(draw, text, badge_y + 10, font_badge, COLORS["white"], x * 2 + badge_w)

    # Standards alignment text
    font_ngss = get_font(28, bold=True)
    draw_centered_text(draw, f"Aligned to ALL {PRODUCT.grade} {PRODUCT.standards_framework} Standards", 700, font_ngss, COLORS["primary_light"], w)

    # Standards list (wide spacing for the 1200-px square layout)
    font_std = get_font(20, bold=False)
    pe_square = "  |  ".join(PRODUCT.pe_strip)
    draw_centered_text(draw, pe_square, 745, font_std, COLORS["near_white"], w)

    # "What's Included" section
    inc_y = 810
    draw_rounded_rect(draw, [80, inc_y, w - 80, inc_y + 240], 15, (35, 70, 90))
    
    font_inc_title = get_font(26, bold=True)
    draw_centered_text(draw, "WHAT'S INCLUDED:", inc_y + 15, font_inc_title, COLORS["accent"], w)
    
    font_inc = get_font(22, bold=False)
    if PRODUCT.delivery_format == "google_site":
        digital_line = "Print + Google Site twin (hosted student site)"
    else:
        digital_line = "Google Slides Digital Escape Room"
    items = [
        digital_line,
        "Printable PDF Version",
        "Teacher Guide + Answer Key",
        "Student Recording Sheet",
    ]
    check_font = get_font(22, bold=True)
    for i, item in enumerate(items):
        iy = inc_y + 55 + i * 42
        # Checkmark
        draw.text((140, iy), "+", font=check_font, fill=COLORS["success"])
        draw.text((170, iy), item, font=font_inc, fill=COLORS["near_white"])

    # Grade level badge (bottom left)
    grade_y = h - 100
    draw_rounded_rect(draw, [40, grade_y, 250, grade_y + 70], 12, COLORS["accent"])
    font_grade = get_font(36, bold=True)
    draw.text((60, grade_y + 12), PRODUCT.grade, font=font_grade, fill=COLORS["white"])

    # "Test Prep" badge (bottom right)
    draw_rounded_rect(draw, [w - 310, grade_y, w - 40, grade_y + 70], 12, COLORS["success"])
    font_tp = get_font(32, bold=True)
    draw.text((w - 290, grade_y + 15), "TEST PREP", font=font_tp, fill=COLORS["white"])

    # Bottom accent bar
    draw.rectangle([0, h - 12, w, h], fill=COLORS["accent"])

    out = str(PRODUCT.output_path("thumbnail_square"))
    img.save(out, quality=95)
    print(f"Saved: {out}")
    return img


def build_wide_preview():
    """Build a 1920x1080 wide preview banner."""
    hero_path = accepted_hero_path()
    if hero_path is not None:
        with Image.open(hero_path) as hero:
            img = composite_wide_from_hero(hero)
        out = str(PRODUCT.output_path("thumbnail_preview"))
        img.save(out, quality=95)
        print(f"Saved (hero composite): {out}")
        return img

    w, h = 1920, 1080
    img = Image.new('RGB', (w, h), COLORS["bg_dark"])
    draw = ImageDraw.Draw(img)

    # Background gradient
    draw_gradient_rect(img, (0, 0, w, h), COLORS["bg_dark"], (15, 35, 50))

    # Decorative elements
    draw_science_decorations(draw, w, h)

    # Top bar
    draw.rectangle([0, 0, w, 10], fill=COLORS["accent"])

    # Left side - Product info (60% of width)
    left_w = int(w * 0.6)
    
    # "ESCAPE ROOM" tag
    draw_rounded_rect(draw, [60, 50, 380, 105], 10, COLORS["accent"])
    font_tag = get_font(30, bold=True)
    draw.text((85, 58), "ESCAPE ROOM", font=font_tag, fill=COLORS["white"])

    # Grade badge next to it
    draw_rounded_rect(draw, [400, 50, 600, 105], 10, COLORS["success"])
    font_grade = get_font(28, bold=True)
    draw.text((420, 60), PRODUCT.grade, font=font_grade, fill=COLORS["white"])

    # Main title
    font_title = get_font(64, bold=True)
    font_title2 = get_font(58, bold=True)
    draw.text((60, 140), TITLE_TOP, font=font_title, fill=COLORS["white"])
    draw.text((60, 215), TITLE_BOTTOM, font=font_title, fill=COLORS["accent"])

    # Subtitle
    font_sub = get_font(30, bold=False)
    draw.text((60, 310), f"{PRODUCT.grade} {PRODUCT.standards_framework} {PRODUCT.subject} Test Prep Review", font=font_sub, fill=COLORS["primary_light"])
    
    # Standards (tighter separators for the narrower left column of the 1920-px banner)
    font_std = get_font(22, bold=False)
    pe_wide = "Covers: " + " | ".join(PRODUCT.pe_strip)
    draw.text((60, 360), pe_wide, font=font_std, fill=COLORS["near_white"])

    # Feature list
    font_feat = get_font(26, bold=True)
    n_rooms_wide = max(1, len(PRODUCT.rooms))
    n_challenges_wide = sum(len(r.get("challenges") or []) for r in PRODUCT.rooms)
    room_feat = (
        f"1 Mini {PRODUCT.subject} Room"
        if n_rooms_wide == 1
        else f"{n_rooms_wide} Themed {PRODUCT.subject} Rooms"
    )
    features = [
        (f"{n_challenges_wide} Rigorous Questions", COLORS["success"]),
        (room_feat, COLORS["primary"]),
        ("Digital + Printable Versions", COLORS["accent"]),
        ("Answer Key + Teacher Guide", COLORS["room1"]),
        ("Student Recording Sheet", COLORS["room2"]),
    ]
    for i, (feat, color) in enumerate(features):
        fy = 430 + i * 45
        draw_rounded_rect(draw, [60, fy, 85, fy + 30], 5, color)
        draw.text((100, fy), feat, font=font_feat, fill=COLORS["near_white"])

    # Right side - Room preview cards (40% of width)
    right_x = left_w + 40
    card_boxes = wide_room_card_boxes(n_rooms_wide, right_x)
    compact_cards = n_rooms_wide > 4
    font_room = get_font(18 if compact_cards else 24, bold=True)
    font_room_desc = get_font(14 if compact_cards else 18, bold=False)
    desc_step = 18 if compact_cards else 28
    title_dy = 8 if compact_cards else 15
    desc_dy = 32 if compact_cards else 55

    for room, (cx, cy, cw, ch) in zip(PRODUCT.rooms, card_boxes):
        preview_name = f"Room {room['number']}: {room['preview_name']}"
        color = COLORS.get(room["color"], COLORS["primary"])
        desc = room["blurb"]
        draw_rounded_rect(draw, [cx, cy, cx + cw, cy + ch], 12, color)
        draw.text((cx + 10, cy + title_dy), preview_name, font=font_room, fill=COLORS["white"])
        lines = desc.split('\n')
        for j, line in enumerate(lines):
            draw.text((cx + 10, cy + desc_dy + j * desc_step), line, font=font_room_desc, fill=COLORS["white"])

    # "TEST PREP" watermark sits under the cards when there are more than four rooms.
    watermark_y = wide_watermark_y(n_rooms_wide, card_boxes)
    font_watermark = get_font(48, bold=True)
    draw.text((right_x + 20, watermark_y), "TEST PREP", font=font_watermark, fill=COLORS["accent"])
    draw.text((right_x + 20, watermark_y + 60), "READY!", font=font_watermark, fill=COLORS["accent"])

    # File format badges at bottom right
    badge_y = h - 120
    formats = ["Google Slides", "PDF", "Answer Key"]
    format_colors = [COLORS["primary"], COLORS["accent2"], COLORS["success"]]
    font_fmt = get_font(22, bold=True)
    
    fx = right_x
    for fmt, fc in zip(formats, format_colors):
        bbox = draw.textbbox((0, 0), fmt, font=font_fmt)
        tw = bbox[2] - bbox[0]
        draw_rounded_rect(draw, [fx, badge_y, fx + tw + 30, badge_y + 42], 8, fc)
        draw.text((fx + 15, badge_y + 8), fmt, font=font_fmt, fill=COLORS["white"])
        fx += tw + 45

    # Bottom bar
    draw.rectangle([0, h - 10, w, h], fill=COLORS["accent"])

    # Bottom left - "Digital + Printable" 
    font_bottom = get_font(24, bold=True)
    draw.text((60, h - 70), "DIGITAL + PRINTABLE  |  45-60 MIN ACTIVITY  |  NO PREP", 
              font=font_bottom, fill=COLORS["primary_light"])

    out = str(PRODUCT.output_path("thumbnail_preview"))
    img.save(out, quality=95)
    print(f"Saved: {out}")
    return img


def build_thumbnail_small(cover: Image.Image | None = None):
    """Build a smaller 600x600 thumbnail for social media / Pinterest."""
    if cover is None:
        cover = build_square_cover()
    thumb = cover.resize((600, 600), Image.LANCZOS)
    out = str(PRODUCT.output_path("thumbnail_small"))
    thumb.save(out, quality=95)
    print(f"Saved: {out}")


def build_all():
    _warn_staging_unaccepted()
    cover = build_square_cover()
    build_wide_preview()
    build_thumbnail_small(cover)
    # Listing copy is part of every product build (pptx and google_site).
    from build_listing import write_listing_copy

    listing_path = write_listing_copy(PRODUCT)
    print(f"Saved: {listing_path}")


if __name__ == "__main__":
    print("Building TPT product thumbnails...\n")
    build_all()
    print("\nAll thumbnails created!")
