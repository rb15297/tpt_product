"""
Build the interactive escape room as separate .pptx decks for sequential teacher release
(Google Slides compatible): Intro_And_Room1.pptx, Room2.pptx, Room3.pptx, Room4.pptx.
Per room: intro, all challenge slides, one room check-in slide, then room code slide.
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

from escape_room_content import ROOMS, COLORS, PRODUCT_TITLE, PRODUCT_SUBTITLE, TAGLINE, MASTER_CODE

def hex_to_rgb(hex_str):
    return RGBColor(int(hex_str[:2], 16), int(hex_str[2:4], 16), int(hex_str[4:6], 16))

def add_shape(slide, left, top, width, height, fill_color=None, shape_type=MSO_SHAPE.RECTANGLE):
    shape = slide.shapes.add_shape(shape_type, left, top, width, height)
    shape.line.fill.background()
    if fill_color:
        shape.fill.solid()
        shape.fill.fore_color.rgb = hex_to_rgb(fill_color)
    else:
        shape.fill.background()
    return shape

def add_text_box(slide, left, top, width, height, text, font_size=18, bold=False, color="text_dark", alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = hex_to_rgb(COLORS.get(color, color))
    p.font.name = font_name
    p.alignment = alignment
    return txBox

def add_multiline_text(slide, left, top, width, height, lines, font_size=16, color="text_dark", alignment=PP_ALIGN.LEFT, font_name="Calibri", line_spacing=1.2):
    """Add text box with multiple paragraphs."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, (text, bold, size_override) in enumerate(lines):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = text
        p.font.size = Pt(size_override or font_size)
        p.font.bold = bold
        p.font.color.rgb = hex_to_rgb(COLORS.get(color, color))
        p.font.name = font_name
        p.alignment = alignment
        p.space_after = Pt(4)
    return txBox

def build_title_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank

    # Background
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = hex_to_rgb(COLORS["primary_dark"])

    # Decorative top bar
    add_shape(slide, Inches(0), Inches(0), Inches(10), Inches(0.8), COLORS["accent"])

    # Title
    add_text_box(slide, Inches(0.5), Inches(1.2), Inches(9), Inches(1),
                 "🔬 " + PRODUCT_TITLE + " 🔬",
                 font_size=28, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)

    # Subtitle
    add_text_box(slide, Inches(1), Inches(2.3), Inches(8), Inches(0.6),
                 PRODUCT_SUBTITLE,
                 font_size=36, bold=True, color="accent", alignment=PP_ALIGN.CENTER)

    # Tagline
    add_text_box(slide, Inches(1.5), Inches(3.2), Inches(7), Inches(1),
                 TAGLINE,
                 font_size=18, bold=False, color="primary_light", alignment=PP_ALIGN.CENTER)

    # Room icons
    room_text = "🧪 Matter  •  🌿 Life  •  🌍 Earth  •  🚀 Space"
    add_text_box(slide, Inches(1), Inches(4.5), Inches(8), Inches(0.6),
                 room_text,
                 font_size=22, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)

    # Instructions
    add_text_box(slide, Inches(1.5), Inches(5.3), Inches(7), Inches(1),
                 "Work through all 4 rooms. Finish every challenge per room,\n"
                 "meet your teacher ONCE — they give ONE digit per answer you chose,\n"
                 "then TEST that digit string on the room code slide!",
                 font_size=15, bold=False, color="primary_light", alignment=PP_ALIGN.CENTER)

    # Footer
    add_shape(slide, Inches(0), Inches(6.8), Inches(10), Inches(0.7), COLORS["accent"])
    add_text_box(slide, Inches(0.5), Inches(6.85), Inches(9), Inches(0.5),
                 "➡️ Click the arrow or press → to begin!",
                 font_size=16, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)


def build_instructions_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = hex_to_rgb(COLORS["bg_light"])

    # Header bar
    add_shape(slide, Inches(0), Inches(0), Inches(10), Inches(0.9), COLORS["primary"])
    add_text_box(slide, Inches(0.5), Inches(0.15), Inches(9), Inches(0.6),
                 "📋 HOW TO PLAY", font_size=28, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)

    instructions = [
        ("1️⃣  READ each challenge carefully.", False, 18),
        ("2️⃣  DISCUSS with your team and choose the best answer.", False, 18),
        ("3️⃣  RECORD each choice (A–D) on the RECORDING SHEET for EVERY challenge in the room.", False, 18),
        ("4️⃣  Complete ALL challenges IN THIS ROOM before any teacher check-in.", False, 18),
        ("5️⃣  Check in ONCE with your TEACHER — show letters for EVERY challenge IN ORDER.", False, 18),
        ("6️⃣  For EACH challenge, your teacher gives ONE digit that matches YOUR CHOSEN letter (Teacher Guide).", False, 17),
        ("7️⃣  Write those digits in challenge order → go to the ROOM CODE slide → enter them and compare.", False, 17),
        ("✅ MATCH = room unlocked. ❌ NO MATCH = fix missed items, revise your sheet, check in AGAIN for new digits!", False, 16),
        ("", False, 10),
        ("⏱️ You have 45-60 minutes to escape!", True, 20),
        ("💡 Tip: Read EVERY answer choice before deciding!", True, 16),
    ]

    add_multiline_text(slide, Inches(1), Inches(1.15), Inches(8), Inches(5.75),
                       instructions, color="text_dark", alignment=PP_ALIGN.LEFT)

    # Footer
    add_shape(slide, Inches(0), Inches(6.8), Inches(10), Inches(0.7), COLORS["primary"])
    add_text_box(slide, Inches(0.5), Inches(6.85), Inches(9), Inches(0.5),
                 "➡️ Ready? Enter Room 1: Matter Station!",
                 font_size=16, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)


def build_room_intro_slide(prs, room):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    room_color = COLORS[room["color"]]

    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = hex_to_rgb(COLORS["primary_dark"])

    # Room header bar
    add_shape(slide, Inches(0), Inches(0), Inches(10), Inches(1.2), room_color)

    add_text_box(slide, Inches(0.5), Inches(0.1), Inches(9), Inches(0.5),
                 f"ROOM {room['number']}", font_size=18, bold=True, color="bg_white",
                 alignment=PP_ALIGN.CENTER)

    add_text_box(slide, Inches(0.5), Inches(0.5), Inches(9), Inches(0.6),
                 f"{room['icon']}  {room['name']}  {room['icon']}",
                 font_size=32, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)

    # Standards label
    add_shape(slide, Inches(1.5), Inches(1.5), Inches(7), Inches(0.5), COLORS["accent"])
    add_text_box(slide, Inches(1.5), Inches(1.5), Inches(7), Inches(0.5),
                 room["standard_label"], font_size=14, bold=True, color="bg_white",
                 alignment=PP_ALIGN.CENTER)

    # Intro text
    add_text_box(slide, Inches(1), Inches(2.3), Inches(8), Inches(3.5),
                 room["intro"], font_size=18, color="primary_light", alignment=PP_ALIGN.CENTER)

    # Number of challenges
    num_c = len(room["challenges"])
    add_text_box(slide, Inches(1), Inches(5.5), Inches(8), Inches(0.95),
                 f"🔒 {num_c} challenges  •  Lock code uses {len(room['code'])} digits (digits follow YOUR chosen letters,\n"
                 "in challenge order → one peer/teacher meeting after finishing this room).\n",
                 font_size=14, bold=True, color="accent", alignment=PP_ALIGN.CENTER)

    # Footer
    add_shape(slide, Inches(0), Inches(6.8), Inches(10), Inches(0.7), room_color)
    add_text_box(slide, Inches(0.5), Inches(6.85), Inches(9), Inches(0.5),
                 "➡️ Start Challenge 1!",
                 font_size=16, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)


def build_challenge_slide(prs, room, challenge, challenge_num, total_challenges):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    room_color = COLORS[room["color"]]

    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = hex_to_rgb(COLORS["bg_light"])

    # Header
    add_shape(slide, Inches(0), Inches(0), Inches(10), Inches(0.8), room_color)
    add_text_box(slide, Inches(0.3), Inches(0.12), Inches(5), Inches(0.5),
                 f"{room['icon']} Room {room['number']}: {room['name']}",
                 font_size=16, bold=True, color="bg_white")
    add_text_box(slide, Inches(6), Inches(0.12), Inches(3.5), Inches(0.5),
                 f"Challenge {challenge_num} of {total_challenges}",
                 font_size=14, bold=True, color="bg_white", alignment=PP_ALIGN.RIGHT)

    # Standard badge
    add_shape(slide, Inches(0.5), Inches(1.0), Inches(3.5), Inches(0.35), COLORS["text_medium"])
    add_text_box(slide, Inches(0.5), Inches(1.0), Inches(3.5), Inches(0.35),
                 f"  {challenge['standard']} | {challenge['crosscut']}",
                 font_size=10, bold=False, color="bg_white")

    # Question
    add_text_box(slide, Inches(0.5), Inches(1.6), Inches(9), Inches(2.2),
                 challenge["question"], font_size=15, color="text_dark")

    # Answer choices - styled as boxes
    choice_top = 3.9
    choice_colors = ["6C63FF", "2ECC71", "E67E22", "C73E1D"]
    for i, choice in enumerate(challenge["choices"]):
        y = choice_top + (i * 0.65)
        add_shape(slide, Inches(0.8), Inches(y), Inches(8.4), Inches(0.55), choice_colors[i])
        add_text_box(slide, Inches(1.0), Inches(y + 0.05), Inches(8), Inches(0.45),
                     choice, font_size=14, bold=False, color="bg_white")

    add_shape(slide, Inches(0), Inches(6.8), Inches(10), Inches(0.7), room_color)
    footer_text = (
        "📝 Record EVERY letter — one check-in yields one digit per answer you picked for this whole room."
    )
    add_text_box(slide, Inches(0.5), Inches(6.85), Inches(9), Inches(0.5),
                 footer_text, font_size=14, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)


def build_room_checkin_slide(prs, room):
    """After all challenges: one slide; students share choices; teacher gives one digit per chosen letter (see guide)."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    room_color = COLORS[room["color"]]
    total_c = len(room["challenges"])
    n_digits = len(room["code"])
    ids_in_order = ", ".join(c["id"] for c in room["challenges"])

    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = hex_to_rgb(COLORS["bg_light"])

    add_shape(slide, Inches(0), Inches(0), Inches(10), Inches(0.8), room_color)
    add_text_box(slide, Inches(0.3), Inches(0.12), Inches(9), Inches(0.5),
                 f"{room['icon']} Room {room['number']} — Teacher check-in (after all challenges here)",
                 font_size=17, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)

    add_shape(slide, Inches(0.75), Inches(0.92), Inches(8.5), Inches(3.35), COLORS["primary"])
    add_text_box(slide, Inches(0.9), Inches(1.0), Inches(8.3), Inches(0.38),
                 "DIGIT LOOP — STUDENTS & TEACHER", font_size=18, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)
    add_text_box(
        slide, Inches(0.92), Inches(1.45), Inches(8.35), Inches(2.72),
        f"You finished ALL {total_c} challenges ({ids_in_order}).\n\n"
        "SHOW your group's chosen letters (A-D) for every challenge — "
        "in challenge order.\n\n"
        "YOUR TEACHER gives ONE DIGIT per challenge matching the LETTER you actually chose — "
        f"whether or not it's correct ({n_digits} digits total).\n\n"
        "WRITE those digits in challenge order.\n\n"
        "THEN go to the next slide → enter that digit string alongside the ROOM CODE LOCK.\n"
        "MATCH = Room passed ✅\n\n"
        "NO MATCH = some picks were wrong. Find which challenges to fix on your recording sheet,\n"
        "bring the sheet BACK for NEW digits … repeat until the string matches 🔁",
        font_size=12, bold=False, color="primary_light", alignment=PP_ALIGN.CENTER,
    )

    add_shape(slide, Inches(1), Inches(4.43), Inches(8), Inches(0.50), COLORS["accent"])
    add_text_box(slide, Inches(1), Inches(4.48), Inches(8), Inches(0.42),
                 "Teachers: letter→digit cheatsheet ONLY in Answer Key PDF — nothing here.",
                 font_size=12, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)

    add_multiline_text(
        slide, Inches(1.05), Inches(5.1), Inches(7.9), Inches(1.05),
        [
            ("Why one classroom stop per room?", True, 13),
            ("Discuss every challenge WITHOUT pausing question-by-question, then tighten answers using the lock-string test.", False, 12),
        ],
        color="text_dark", alignment=PP_ALIGN.LEFT,
    )

    add_shape(slide, Inches(0), Inches(6.8), Inches(10), Inches(0.7), room_color)
    add_text_box(slide, Inches(0.5), Inches(6.85), Inches(9), Inches(0.5),
                 "➡️ NEXT: ROOM CODE LOCK — Try the digits from your teacher",
                 font_size=15, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)


def build_room_code_slide(prs, room):
    """Code entry/reveal slide at end of each room."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    room_color = COLORS[room["color"]]

    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = hex_to_rgb(COLORS["primary_dark"])

    # Header
    add_shape(slide, Inches(0), Inches(0), Inches(10), Inches(1), room_color)
    add_text_box(slide, Inches(0.5), Inches(0.15), Inches(9), Inches(0.6),
                 f"🔒 ROOM {room['number']} LOCK — {room['name']}",
                 font_size=26, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)

    add_text_box(slide, Inches(1), Inches(1.2), Inches(8), Inches(1.05),
                 "Enter the digits your teacher gave you. Does it match the room code?",
                 font_size=19, color="primary_light", alignment=PP_ALIGN.CENTER)

    # Code reveal box
    add_shape(slide, Inches(2.5), Inches(2.5), Inches(5), Inches(1.5), COLORS["accent"])
    add_text_box(slide, Inches(2.5), Inches(2.6), Inches(5), Inches(0.5),
                 "🔓 ROOM CODE:", font_size=18, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)
    add_text_box(slide, Inches(2.5), Inches(3.1), Inches(5), Inches(0.8),
                 room["code"], font_size=48, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)

    # Status message
    msg = "✅ If it matches → this room passes!" if room["number"] < 4 else "✅ If it matches → head to FINAL UNLOCK!"
    add_text_box(slide, Inches(1), Inches(4.33), Inches(8), Inches(0.45),
                 msg, font_size=15, bold=True, color="success", alignment=PP_ALIGN.CENTER)

    add_text_box(slide, Inches(1), Inches(4.85), Inches(8), Inches(0.92),
                 "❌ Not a match?\nThose digits came from SOME wrong answers.\nCorrect your recording sheet "
                 "→ return to your teacher → get a fresh digit string.",
                 font_size=12, color="accent2", alignment=PP_ALIGN.CENTER)

    # Footer
    next_text = f"➡️ Proceed to Room {room['number']+1}!" if room["number"] < 4 else "➡️ Proceed to FINAL UNLOCK!"
    add_shape(slide, Inches(0), Inches(6.8), Inches(10), Inches(0.7), room_color)
    add_text_box(slide, Inches(0.5), Inches(6.85), Inches(9), Inches(0.5),
                 next_text, font_size=16, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)


def build_final_unlock_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = hex_to_rgb(COLORS["primary_dark"])

    # Celebration header
    add_shape(slide, Inches(0), Inches(0), Inches(10), Inches(1.2), COLORS["accent"])
    add_text_box(slide, Inches(0.5), Inches(0.2), Inches(9), Inches(0.8),
                 "🎉 MASTER OVERRIDE — FINAL UNLOCK 🎉",
                 font_size=30, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)

    # Instructions
    add_text_box(slide, Inches(1), Inches(1.5), Inches(8), Inches(0.8),
                 "Enter the codes from ALL FOUR ROOMS to unlock the lab!",
                 font_size=20, color="primary_light", alignment=PP_ALIGN.CENTER)

    # Code boxes for each room
    room_labels = ["🧪 Room 1", "🌿 Room 2", "🌍 Room 3", "🚀 Room 4"]
    room_codes = [r["code"] for r in ROOMS]
    room_cs = ["room1", "room2", "room3", "room4"]

    for i in range(4):
        x = 0.5 + (i * 2.35)
        add_shape(slide, Inches(x), Inches(2.6), Inches(2.1), Inches(1.2), COLORS[room_cs[i]])
        add_text_box(slide, Inches(x), Inches(2.65), Inches(2.1), Inches(0.4),
                     room_labels[i], font_size=12, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)
        add_text_box(slide, Inches(x), Inches(3.0), Inches(2.1), Inches(0.6),
                     room_codes[i], font_size=28, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)

    # Master code
    add_shape(slide, Inches(1.5), Inches(4.3), Inches(7), Inches(1.2), COLORS["success"])
    add_text_box(slide, Inches(1.5), Inches(4.35), Inches(7), Inches(0.4),
                 "🔓 MASTER CODE:", font_size=18, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)
    add_text_box(slide, Inches(1.5), Inches(4.75), Inches(7), Inches(0.6),
                 MASTER_CODE, font_size=32, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)

    # Escape message
    add_text_box(slide, Inches(1), Inches(5.8), Inches(8), Inches(0.8),
                 "🎊 CONGRATULATIONS! YOU ESCAPED THE SCIENCE LAB! 🎊\n"
                 "The rogue AI has been defeated and all experiments are saved!",
                 font_size=18, bold=True, color="accent", alignment=PP_ALIGN.CENTER)


def build_credits_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = hex_to_rgb(COLORS["primary"])

    add_text_box(slide, Inches(1), Inches(1.0), Inches(8), Inches(0.6),
                 "🔬 The Science Lab Lockdown 🔬",
                 font_size=28, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)

    add_text_box(slide, Inches(1), Inches(1.8), Inches(8), Inches(0.5),
                 "5th Grade NGSS Science Test Prep Escape Room",
                 font_size=18, color="primary_light", alignment=PP_ALIGN.CENTER)

    lines = [
        ("Standards Covered:", True, 16),
        ("5-PS1-1, 5-PS1-2, 5-PS1-3, 5-PS1-4", False, 14),
        ("5-LS1-1, 5-LS2-1", False, 14),
        ("5-ESS1-1, 5-ESS1-2, 5-ESS2-1, 5-ESS2-2, 5-ESS3-1", False, 14),
        ("5-PS2-1", False, 14),
        ("", False, 10),
        ("Thank you for your purchase!", True, 18),
        ("If you enjoyed this resource, please leave a review on TPT!", False, 14),
        ("", False, 10),
        ("© 2026 All rights reserved.", False, 12),
        ("For classroom use only. Not for redistribution.", False, 12),
    ]

    add_multiline_text(slide, Inches(1), Inches(2.5), Inches(8), Inches(4),
                       lines, color="bg_white", alignment=PP_ALIGN.CENTER)


def new_presentation():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    return prs


def add_room_to_presentation(prs, room):
    """Room intro, all challenge slides, one room check-in slide, then room code slide."""
    build_room_intro_slide(prs, room)
    total_c = len(room["challenges"])
    for i, challenge in enumerate(room["challenges"]):
        build_challenge_slide(prs, room, challenge, i + 1, total_c)
    build_room_checkin_slide(prs, room)
    build_room_code_slide(prs, room)


def main():
    out_dir = os.path.expanduser("~/tpt_product/output")
    os.makedirs(out_dir, exist_ok=True)

    prs_intro = new_presentation()
    build_title_slide(prs_intro)
    build_instructions_slide(prs_intro)
    add_room_to_presentation(prs_intro, ROOMS[0])
    path_intro = os.path.join(out_dir, "Intro_And_Room1.pptx")
    prs_intro.save(path_intro)
    print(f"Saved: {path_intro} ({len(prs_intro.slides)} slides)")

    for room in ROOMS[1:]:
        prs = new_presentation()
        add_room_to_presentation(prs, room)
        if room["number"] == 4:
            build_final_unlock_slide(prs)
            build_credits_slide(prs)
        out_name = f"Room{room['number']}.pptx"
        out_path = os.path.join(out_dir, out_name)
        prs.save(out_path)
        print(f"Saved: {out_path} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
