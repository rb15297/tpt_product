"""
Build professional TPT product thumbnails using Pillow.
Creates:
1. Main product cover (1:1 square for TPT listing, 1200x1200)
2. Wide preview banner (16:9 for TPT preview, 1920x1080)

Design approach: Bold color blocking + strong typography + geometric accents.
This matches what top-selling TPT products use.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
import math

from product import PRODUCT


def hex_to_rgb_tuple(h: str) -> tuple[int, int, int]:
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


OUTPUT_DIR = str(PRODUCT.output_dir)

# Derive RGB tuples from PRODUCT.colors. The spec uses semantic hex keys;
# we map them 1:1 to the original tuple constants below. "near_white" has no
# spec equivalent and stays as a derived neutral.
COLORS = {
    "bg_dark":       hex_to_rgb_tuple(PRODUCT.colors["primary_dark"]),
    "primary":       hex_to_rgb_tuple(PRODUCT.colors["primary"]),
    "primary_light": hex_to_rgb_tuple(PRODUCT.colors["primary_light"]),
    "accent":        hex_to_rgb_tuple(PRODUCT.colors["accent"]),
    "accent2":       hex_to_rgb_tuple(PRODUCT.colors["accent2"]),
    "success":       hex_to_rgb_tuple(PRODUCT.colors["success"]),
    "purple":        hex_to_rgb_tuple(PRODUCT.colors["room1"]),
    "white":         (255, 255, 255),
    "near_white":    (245, 245, 245),
    "dark":          hex_to_rgb_tuple(PRODUCT.colors["text_dark"]),
    "room1":         hex_to_rgb_tuple(PRODUCT.colors["room1"]),
    "room2":         hex_to_rgb_tuple(PRODUCT.colors["room2"]),
    "room3":         hex_to_rgb_tuple(PRODUCT.colors["room3"]),
    "room4":         hex_to_rgb_tuple(PRODUCT.colors["room4"]),
}

# Two-line title derived from subtitle (e.g. "The Science Lab Lockdown" → "THE SCIENCE" / "LAB LOCKDOWN")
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


def draw_room_icons_row(draw, y, w, icon_size=60):
    """Draw the 4 room color icons in a row."""
    room_data = [
        (COLORS["room1"], "PS1"),
        (COLORS["room2"], "LS"),
        (COLORS["room3"], "ESS"),
        (COLORS["room4"], "ESS1"),
    ]
    total_width = len(room_data) * (icon_size + 20) - 20
    start_x = (w - total_width) // 2
    
    font_small = get_font(18, bold=True)
    for i, (color, label) in enumerate(room_data):
        x = start_x + i * (icon_size + 20)
        draw_rounded_rect(draw, [x, y, x + icon_size, y + icon_size], 10, color)
        # Center label in box
        bbox = draw.textbbox((0, 0), label, font=font_small)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        draw.text((x + (icon_size - tw) // 2, y + (icon_size - th) // 2), label, 
                  font=font_small, fill=COLORS["white"])


def build_square_cover():
    """Build the main 1200x1200 TPT product cover."""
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

    # Science domains strip
    strip_y = 490
    draw.rectangle([0, strip_y, w, strip_y + 70], fill=(*COLORS["dark"], ))
    
    domains = ["Matter", "Ecosystems", "Earth", "Space"]
    domain_colors = [COLORS["room1"], COLORS["room2"], COLORS["room3"], COLORS["room4"]]
    domain_icons = ["PS1", "LS", "ESS2", "ESS1"]
    
    font_domain = get_font(22, bold=True)
    box_w = 240
    total = box_w * 4 + 30 * 3
    start_x = (w - total) // 2
    
    for i in range(4):
        x = start_x + i * (box_w + 30)
        draw_rounded_rect(draw, [x, strip_y + 10, x + box_w, strip_y + 58], 8, domain_colors[i])
        draw_centered_text(draw, f"{domains[i]}", strip_y + 18, font_domain, COLORS["white"], x * 2 + box_w)

    # Feature badges
    badge_y = 600
    badges = [
        ("14 Rigorous Questions", COLORS["success"]),
        ("4 Themed Rooms", COLORS["primary"]),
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

    # "Aligned to NGSS Standards" text
    font_ngss = get_font(28, bold=True)
    draw_centered_text(draw, f"Aligned to ALL {PRODUCT.grade} {PRODUCT.standards_framework} Standards", 700, font_ngss, COLORS["primary_light"], w)

    # Standards list
    font_std = get_font(20, bold=False)
    draw_centered_text(draw, "5-PS1  |  5-LS1  |  5-LS2  |  5-ESS1  |  5-ESS2  |  5-ESS3", 745, font_std, COLORS["near_white"], w)

    # "What's Included" section
    inc_y = 810
    draw_rounded_rect(draw, [80, inc_y, w - 80, inc_y + 240], 15, (35, 70, 90))
    
    font_inc_title = get_font(26, bold=True)
    draw_centered_text(draw, "WHAT'S INCLUDED:", inc_y + 15, font_inc_title, COLORS["accent"], w)
    
    font_inc = get_font(22, bold=False)
    items = [
        "Google Slides Digital Escape Room (31 slides across 4 decks)",
        "Printable PDF Version (11 pages)",
        "Teacher Guide + Answer Key (7 pages)",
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
    
    # Standards
    font_std = get_font(22, bold=False)
    draw.text((60, 360), "Covers: 5-PS1 | 5-LS1 | 5-LS2 | 5-ESS1 | 5-ESS2 | 5-ESS3", 
              font=font_std, fill=COLORS["near_white"])

    # Feature list
    font_feat = get_font(26, bold=True)
    features = [
        ("14 Rigorous, Three-Dimensional Questions", COLORS["success"]),
        ("4 Themed Science Rooms", COLORS["primary"]),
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
    card_w = 380
    card_h = 200
    
    rooms = [
        ("Room 1: Matter", COLORS["room1"], "Properties, Conservation\nof Mass, Chemical Changes"),
        ("Room 2: Life", COLORS["room2"], "Plant Growth, Food Webs\nMatter Cycling"),
        ("Room 3: Earth", COLORS["room3"], "Earth's Spheres, Water\nDistribution, Resources"),
        ("Room 4: Space", COLORS["room4"], "Star Brightness, Shadows\nSeasonal Constellations"),
    ]

    font_room = get_font(24, bold=True)
    font_room_desc = get_font(18, bold=False)
    
    for i, (name, color, desc) in enumerate(rooms):
        row = i // 2
        col = i % 2
        cx = right_x + col * (card_w // 2 + 15)
        cy = 50 + row * (card_h + 20)
        cw = card_w // 2
        ch = card_h
        
        draw_rounded_rect(draw, [cx, cy, cx + cw, cy + ch], 12, color)
        # Room name
        draw.text((cx + 15, cy + 15), name, font=font_room, fill=COLORS["white"])
        # Desc
        lines = desc.split('\n')
        for j, line in enumerate(lines):
            draw.text((cx + 15, cy + 55 + j * 28), line, font=font_room_desc, fill=(*COLORS["white"][:3],))

    # "TEST PREP" large watermark in right area
    font_watermark = get_font(48, bold=True)
    draw.text((right_x + 20, 520), "TEST PREP", font=font_watermark, fill=COLORS["accent"])
    draw.text((right_x + 20, 580), "READY!", font=font_watermark, fill=COLORS["accent"])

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


def build_thumbnail_small():
    """Build a smaller 600x600 thumbnail for social media / Pinterest."""
    # Resize the square cover
    cover = build_square_cover()
    thumb = cover.resize((600, 600), Image.LANCZOS)
    out = str(PRODUCT.output_path("thumbnail_small"))
    thumb.save(out, quality=95)
    print(f"Saved: {out}")


if __name__ == "__main__":
    print("Building TPT product thumbnails...\n")
    build_square_cover()
    build_wide_preview()
    build_thumbnail_small()
    print("\nAll thumbnails created!")
