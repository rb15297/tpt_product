"""
Build PDF files for the escape room:
1. Teacher Guide (with answer key and standards alignment)
2. Student Recording Sheet
3. Printable Escape Room version
"""
from fpdf import FPDF

from delivery_copy import TPT_REVIEW_ASK, all_rooms_unlock_line, master_code_blanks
from product import PRODUCT

ROOMS = PRODUCT.rooms
TEACHER_NOTES = PRODUCT.teacher_notes

def sanitize(text):
    """Replace unicode chars with ASCII equivalents for PDF compatibility."""
    replacements = {
        '\u2014': '--',   # em dash
        '\u2013': '-',    # en dash
        '\u2018': "'",    # left single quote
        '\u2019': "'",    # right single quote  
        '\u201c': '"',    # left double quote
        '\u201d': '"',    # right double quote
        '\u2022': '*',    # bullet
        '\u2026': '...',  # ellipsis
        '\u00b2': '2',    # superscript 2
        '\u2082': '2',    # subscript 2
        '\u2081': '1',    # subscript 1
        '\u00b0': 'deg',  # degree symbol
        # Emojis - replace with text
        '\U0001f52c': '[LAB]',
        '\U0001f52c': '[LAB]',
        '\U0001f9ea': '[TEST]',
        '\U0001f33f': '[LEAF]',
        '\U0001f30d': '[EARTH]',
        '\U0001f680': '[ROCKET]',
        '\U0001f512': '[LOCK]',
        '\U0001f513': '[UNLOCK]',
        '\U0001f511': '[KEY]',
        '\U0001f389': '[!]',
        '\U0001f38a': '[!]',
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    # Remove any remaining non-latin1 chars
    text = text.encode('latin-1', errors='replace').decode('latin-1')
    return text


def hex_to_rgb_tuple(h: str) -> tuple[int, int, int]:
    """Convert 'F18F01' style hex to (r,g,b) int tuple for FPDF set_*_color."""
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def _rgb(key: str) -> tuple[int, int, int]:
    return hex_to_rgb_tuple(PRODUCT.colors[key])


PRIMARY_DARK = _rgb("primary_dark")  # 1B3A4B = (27,58,75); was wrongly hardcoded as (43,58,75) in v1.0
PRIMARY = _rgb("primary")
ACCENT = _rgb("accent")
SUCCESS = _rgb("success")
TEXT_DARK = _rgb("text_dark")
TEXT_MEDIUM = _rgb("text_medium")
WHITE = _rgb("bg_white")  # FFFFFF = (255,255,255); spec-derived to match build_thumbnails.COLORS["white"]
GRAY_HEADER = (100, 100, 100)
GRAY_FOOTER = (150, 150, 150)
GRAY_MUTED = (120, 120, 120)
GRAY_LABEL = (50, 50, 50)
GRAY_SUB = (60, 60, 60)


class EscapeRoomPDF(FPDF):
    def __init__(self, title="", *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.doc_title = sanitize(title)

    def header(self):
        if self.page_no() > 1 or not hasattr(self, '_skip_first_header') or not self._skip_first_header:
            self.set_font('Helvetica', 'B', 9)
            self.set_text_color(*GRAY_HEADER)
            self.cell(0, 8, self.doc_title, new_x="LMARGIN", new_y="NEXT", align='L')
            self.set_draw_color(*GRAY_HEADER)
            rule_y = self.get_y()
            self.line(10, rule_y, 200, rule_y)
            self.ln(3)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(*GRAY_FOOTER)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', new_x="LMARGIN", new_y="NEXT", align='C')

    def cell(self, *args, **kwargs):
        # Sanitize text if present
        if args and len(args) >= 3 and isinstance(args[2], str):
            args = list(args)
            args[2] = sanitize(args[2])
            args = tuple(args)
        return super().cell(*args, **kwargs)

    def multi_cell(self, *args, **kwargs):
        if args and len(args) >= 3 and isinstance(args[2], str):
            args = list(args)
            args[2] = sanitize(args[2])
            args = tuple(args)
        return super().multi_cell(*args, **kwargs)

    def fitted_cell(
        self,
        text,
        h,
        *,
        max_size,
        min_size=10,
        style="B",
        align="C",
        fill=False,
        new_x="LMARGIN",
        new_y="NEXT",
    ):
        """Draw a single-line cell, shrinking font until text fits; wrap if still too wide."""
        clean = sanitize(text)
        for size in range(max_size, min_size - 1, -1):
            self.set_font("Helvetica", style, size)
            if self.get_string_width(clean) <= self.epw - 0.5:
                self.cell(0, h, text, new_x=new_x, new_y=new_y, align=align, fill=fill)
                return
        self.set_font("Helvetica", style, min_size)
        self.multi_cell(0, max(5, int(h * 0.55)), text, new_x=new_x, new_y=new_y, align=align, fill=fill)

    def section_title(self, text, color: tuple = PRIMARY_DARK):
        r, g, b = color
        self.set_font('Helvetica', 'B', 16)
        self.set_text_color(r, g, b)
        self.cell(0, 10, text, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(r, g, b)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)

    def sub_title(self, text, color: tuple = PRIMARY):
        r, g, b = color
        self.set_font('Helvetica', 'B', 13)
        self.set_text_color(r, g, b)
        self.cell(0, 8, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def body_text(self, text, bold=False):
        self.set_font('Helvetica', 'B' if bold else '', 11)
        self.set_text_color(*TEXT_DARK)
        self.multi_cell(0, 6, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def bullet_list(self, items):
        self.set_font('Helvetica', '', 11)
        self.set_text_color(*TEXT_DARK)
        for item in items:
            self.cell(8)
            self.cell(5, 6, chr(8226))
            self.multi_cell(0, 6, f" {item}", new_x="LMARGIN", new_y="NEXT")
            self.ln(1)
        self.ln(2)


def build_teacher_guide():
    pdf = EscapeRoomPDF(
        title=f"Teacher Guide — {PRODUCT.grade} {PRODUCT.standards_framework} {PRODUCT.subject} Escape Room"
    )
    pdf._skip_first_header = True
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    # --- Cover Page ---
    pdf.add_page()
    pdf.ln(25)
    pdf.set_font('Helvetica', 'B', 28)
    pdf.set_text_color(*PRIMARY_DARK)
    pdf.cell(0, 15, "TEACHER GUIDE", new_x="LMARGIN", new_y="NEXT", align='C')
    pdf.ln(3)
    pdf.set_text_color(*ACCENT)
    pdf.fitted_cell(PRODUCT.subtitle, 10, max_size=18, min_size=12, align='C')
    pdf.ln(2)
    pdf.set_font('Helvetica', '', 14)
    pdf.set_text_color(*PRIMARY)
    pdf.cell(0, 8, f"{PRODUCT.grade} {PRODUCT.standards_framework} {PRODUCT.subject} Test Prep Escape Room", new_x="LMARGIN", new_y="NEXT", align='C')
    pdf.ln(10)
    pdf.set_font('Helvetica', '', 11)
    pdf.set_text_color(*TEXT_MEDIUM)
    pdf.cell(0, 6, "Includes: Setup Instructions, Standards Alignment,", new_x="LMARGIN", new_y="NEXT", align='C')
    pdf.cell(0, 6, "Answer Key, and Differentiation Tips", new_x="LMARGIN", new_y="NEXT", align='C')
    pdf.ln(20)
    pdf.set_font('Helvetica', 'I', 10)
    pdf.set_text_color(*GRAY_FOOTER)
    pdf.cell(0, 6, PRODUCT.copyright_text, new_x="LMARGIN", new_y="NEXT", align='C')

    # --- Setup Instructions ---
    pdf._skip_first_header = False
    pdf.add_page()
    pdf.section_title("Setup Instructions")

    pdf.sub_title("Overview")
    if PRODUCT.delivery_format == "google_site":
        pdf.body_text(
            f"This escape room reviews all {PRODUCT.grade} {PRODUCT.standards_framework} "
            f"{PRODUCT.subject} standards through an engaging, game-based activity. "
            "Students work through 4 themed rooms in a self-paced web site.\n\n"
            "SELF-PACED FLOW (each room):\n"
            "  * Students choose one letter per challenge (A–D).\n"
            "  * Choices are saved in the browser as they go.\n"
            "  * On the room unlock page they tap Unlock — correct answers open the next room.\n"
            "  * No teacher digit handoff is required for the digital site.\n\n"
            "The Answer Key choice-to-digit maps below still support printable / hybrid use "
            "and remediation. Soft check: determined students can inspect page source; "
            "this digital format is designed for classroom trust and async / sub days."
        )
    else:
        pdf.body_text(
            f"This escape room reviews all {PRODUCT.grade} {PRODUCT.standards_framework} "
            f"{PRODUCT.subject} standards through "
            "an engaging, game-based activity. Students work through 4 themed rooms. "
            "In EACH room they finish EVERY challenge BEFORE meeting you once.\n\n"
            "DIGIT FLOW (each room):\n"
            "  * Students circle one letter per challenge (A-D) IN ORDER.\n"
            "  * At check-in students show THEIR chosen letters.\n"
            "  * For EACH challenge you give ONE digit — the digit tied to THEIR chosen letter "
            "(use the Answer Key choice-to-digit map for that challenge).\n"
            "  * Students concatenate those digits in challenge order.\n"
            "  * On the ROOM CODE slide they COMPARE their string against the ROOM CODE shown there.\n"
            "       - MATCH: their choices line up with the correct science answers (the code matches).\n"
            "       - NO MATCH: revise wrong items on the sheet and check in again until the string matches.\n\n"
            "Teachers use the choice-to-digit Answer Key below — one digit per challenge "
            "for the letter teams actually circled."
        )

    pdf.sub_title("Time Required")
    pdf.body_text(f"Setup: {TEACHER_NOTES['setup_time']}")
    pdf.body_text(f"Activity: {TEACHER_NOTES['activity_time']}")
    pdf.body_text(f"Grouping: {TEACHER_NOTES['grouping']}")

    pdf.sub_title("Materials — Digital Version")
    pdf.bullet_list(TEACHER_NOTES["materials_digital"])

    pdf.sub_title("Materials — Printable Version")
    pdf.bullet_list(TEACHER_NOTES["materials_print"])

    if PRODUCT.delivery_format == "google_site":
        pdf.sub_title("Digital Version Setup (Google Site)")
        pdf.body_text(
            "Students use the seller-hosted escape room link (no PowerPoint upload). "
            "Share the link via Google Classroom or your LMS. Students work self-paced: "
            "answer every challenge in a room, then unlock to continue. "
            "Optional: distribute recording sheets for accountability."
        )
        pdf.body_text(f"Student site URL: {PRODUCT.google_site_url}")
        pdf.body_text("1. Open the student site URL above")
        pdf.body_text("2. Share with students as viewers (or post the link in your LMS)")
        pdf.body_text("3. Optionally issue one room at a time by posting only that room URL")
        pdf.body_text("4. Distribute recording sheets (print or digital) if desired")
        pdf.body_text(
            "5. Use the Answer Key below for print/hybrid remediation — "
            "digit maps are not needed for the self-paced site unlock"
        )
    else:
        pdf.sub_title("Digital Version Setup (Google Slides)")
        pdf.body_text(
            "Issue one room deck at a time. Teams finish all challenges in that room, "
            "then meet you once. Use the Answer Key tables: for each challenge, read the letter "
            "the team chose (A–D) "
            "and announce the matching digit in challenge order. Do not give a code that "
            "ignores their actual choices.\n\n"
            "IMPORTANT: Do not hand out the full room code as a fixed phrase. Every digit must "
            "correspond to the "
            "letter they chose for that challenge via the chart so the room code becomes a "
            "check on their work."
        )
        intro_deck = PRODUCT.output_files["intro_deck"]
        room_pat = PRODUCT.output_files["room_deck_pattern"]
        pdf.body_text(
            f"Includes four decks: {intro_deck} (title, how-to-play, Room 1), "
            f"{room_pat.format(n=2)}, {room_pat.format(n=3)}, and "
            f"{room_pat.format(n=4)} (Room 4 plus final unlock and credits)."
        )
        pdf.body_text("1. Upload only the deck students should see to Google Drive")
        pdf.body_text("2. Open with Google Slides")
        pdf.body_text("3. Share with students via Google Classroom or a shared link")
        pdf.body_text("4. Set sharing to 'Viewer' so students cannot edit slides")
        pdf.body_text("5. Distribute recording sheets (print or digital)")

    pdf.sub_title("Printable Version Setup")
    pdf.body_text("1. Print one set of room challenge pages per group")
    pdf.body_text("2. Print recording sheets (one per student)")
    pdf.body_text("3. Optional: Place each room's pages in a separate envelope/folder")
    pdf.body_text("4. Optional: Set up room stations around the classroom")
    pdf.body_text("5. Groups rotate through rooms or work through in sequence")

    # --- Standards Alignment ---
    pdf.add_page()
    pdf.section_title(f"{PRODUCT.standards_framework} Standards Alignment")

    for room in ROOMS:
        pdf.sub_title(f"Room {room['number']}: {room['name']} — {room['standard_label']}")
        for ch in room["challenges"]:
            pdf.set_font('Helvetica', 'B', 10)
            pdf.set_text_color(*TEXT_DARK)
            pdf.cell(0, 6, f"Challenge {ch['id']}:", new_x="LMARGIN", new_y="NEXT")
            pdf.set_font('Helvetica', '', 10)
            items = [
                f"Performance Expectation: {ch['standard']}",
                f"Science & Engineering Practice: {ch['practice']}",
                f"Crosscutting Concept: {ch['crosscut']}",
            ]
            pdf.bullet_list(items)

    # --- Answer Key ---
    pdf.add_page()
    pdf.section_title("Answer Key", color=SUCCESS)

    pdf.body_text(
        "When a team checks in, ask to see every answer in challenge order. For each row, look up the digit for "
        "the letter they circled (the full A/B/C/D map is below). They write those digits side by side and compare "
        "to the room code on the Room Code slide.\n\n"
        "If the string matches the printed room code (and you used the key consistently), their science answers are correct. "
        "If it does not match, at least one chosen letter is wrong—they fix the sheet and return for updated digits."
    )
    pdf.ln(2)

    for room in ROOMS:
        pdf.sub_title(f"Room {room['number']}: {room['name']} (Code: {room['code']})")
        for ch in room["challenges"]:
            d = ch["digits"]
            dk = "  |  ".join(f"{L} -> {d[L]}" for L in "ABCD")
            correct_digit = d[ch["answer"]]
            pdf.set_font('Helvetica', 'B', 11)
            pdf.set_text_color(*TEXT_DARK)
            line1 = (
                f"Challenge {ch['id']} ({ch['standard']}): "
                f"correct letter = {ch['answer']} -> digit {correct_digit} toward room code"
            )
            pdf.cell(0, 7, line1, new_x="LMARGIN", new_y="NEXT")
            pdf.set_font('Helvetica', 'I', 10)
            pdf.set_text_color(*GRAY_SUB)
            pdf.cell(0, 6, "  Choice-to-digit map (announce the digit for THEIR letter):", new_x="LMARGIN", new_y="NEXT")
            pdf.set_font('Helvetica', '', 10)
            pdf.set_text_color(*GRAY_LABEL)
            pdf.multi_cell(0, 5, f"  {dk}", new_x="LMARGIN", new_y="NEXT")
            pdf.set_font('Helvetica', '', 10)
            pdf.set_text_color(*TEXT_MEDIUM)
            pdf.multi_cell(0, 5, f"  Rationale: {ch['explanation']}", new_x="LMARGIN", new_y="NEXT")
            pdf.ln(3)
        pdf.ln(3)

    pdf.sub_title(f"Master Code: {PRODUCT.master_code}")

    # --- Differentiation Tips ---
    pdf.add_page()
    pdf.section_title("Differentiation Tips")

    pdf.sub_title("For Struggling Learners")
    pdf.bullet_list(TEACHER_NOTES["differentiation"]["struggling"])

    pdf.sub_title("For Advanced Learners")
    pdf.bullet_list(TEACHER_NOTES["differentiation"]["advanced"])

    pdf.sub_title("Accommodation Ideas")
    pdf.bullet_list([
        "Read challenges aloud for students who need auditory support",
        "Provide enlarged print versions for students with visual needs",
        "Allow extra time beyond the suggested 45-60 minutes",
        "Let students work in pairs instead of larger groups",
        "Provide sentence starters for written explanation extensions",
    ])

    pdf.sub_title("Assessment Suggestions")
    pdf.bullet_list([
        "Use the recording sheet as a formative assessment",
        "Note which rooms/questions students struggled with for reteaching",
        "Have students write reflections on their weakest science area",
        "Follow up with targeted practice on missed standards",
    ])

    # --- Leave a Review (always last section) ---
    if pdf.get_y() > 230:
        pdf.add_page()
    pdf.section_title("Leave a Review")
    pdf.body_text(TPT_REVIEW_ASK)

    out = str(PRODUCT.output_path("teacher_guide"))
    pdf.output(out)
    print(f"Saved: {out} ({pdf.page_no()} pages)")


def build_recording_sheet():
    pdf = EscapeRoomPDF(title=f"Student Recording Sheet — {PRODUCT.subtitle}")
    pdf._skip_first_header = True
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    pdf.add_page()
    pdf.ln(3)
    pdf.set_text_color(*PRIMARY_DARK)
    pdf.set_font('Helvetica', 'B', 22)
    subtitle_clean = sanitize(PRODUCT.subtitle)
    if pdf.get_string_width(subtitle_clean) <= pdf.epw - 0.5:
        pdf.cell(0, 10, PRODUCT.subtitle, new_x="LMARGIN", new_y="NEXT", align='C')
    else:
        pdf.cell(0, 10, PRODUCT.title, new_x="LMARGIN", new_y="NEXT", align='C')
        pdf.ln(1)
        pdf.set_text_color(*PRIMARY_DARK)
        pdf.fitted_cell(PRODUCT.subtitle, 7, max_size=12, min_size=10, align='C')
    pdf.set_font('Helvetica', 'B', 16)
    pdf.set_text_color(*ACCENT)
    pdf.cell(0, 8, "STUDENT RECORDING SHEET", new_x="LMARGIN", new_y="NEXT", align='C')
    pdf.ln(5)

    # Name / Date / Team
    pdf.set_font('Helvetica', '', 12)
    pdf.set_text_color(*TEXT_DARK)
    pdf.cell(60, 8, "Name: ____________________________")
    pdf.cell(60, 8, "Date: ______________")
    pdf.cell(60, 8, "Team: ______________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)
    pdf.set_font('Helvetica', 'I', 10)
    pdf.set_text_color(*TEXT_MEDIUM)
    pdf.multi_cell(
        0, 5,
        "DIGIT FLOW: Solve every challenge in a room BEFORE meeting the teacher ONCE.\n\n"
        "Show your group's chosen letters A-D IN ORDER.\n\n"
        "For EACH challenge, your teacher gives ONE digit tied to whichever letter YOUR team ACTUALLY circled "
        "(not automatically the correct science answer—you test that NEXT).\n\n"
        "Write those digits LEFT-TO-RIGHT following the challenge IDs for that room, then hurry to "
        "the ROOM CODE slides to see if YOUR string MATCHES.\n\n"
        "- MATCH => room locked open.\n\n"
        "- MIS-MATCH => fix the sheet FIRST, revisit your teacher SECOND for a rebuilt digit string!",
        new_x="LMARGIN", new_y="NEXT", align='C',
    )
    pdf.ln(5)

    room_emojis = [f"Room {r['number']}: {r['name']}" for r in ROOMS]

    for idx, room in enumerate(ROOMS):
        # Room header
        pdf.set_fill_color(*PRIMARY)
        pdf.set_text_color(*WHITE)
        pdf.set_font('Helvetica', 'B', 13)
        pdf.cell(0, 8, f"  {room['icon']}  {room_emojis[idx]}", new_x="LMARGIN", new_y="NEXT", fill=True)
        pdf.ln(2)

        # Challenge rows
        pdf.set_text_color(*TEXT_DARK)
        for ch in room["challenges"]:
            pdf.set_font('Helvetica', 'B', 11)
            pdf.cell(40, 7, f"  Challenge {ch['id']}:")
            pdf.set_font('Helvetica', '', 11)
            pdf.cell(75, 7, "My Answer:  A  B  C  D")
            pdf.cell(0, 7, f"({ch['standard']})", new_x="LMARGIN", new_y="NEXT")
            pdf.ln(1)

        # Room digit boxes (challenge order echoed in label so teams align digits)
        pdf.set_font('Helvetica', 'B', 12)
        pdf.set_draw_color(*ACCENT)
        seq = " -> ".join(c["id"] for c in room["challenges"])
        box_label = (
            f"  ROOM {room['number']} — teacher digits ({seq}):"
            + "  " + (" ___ " * len(room["code"]))
        )
        pdf.multi_cell(0, 9, box_label, new_x="LMARGIN", new_y="NEXT", border=1)
        pdf.ln(4)

    # Master code
    pdf.ln(3)
    pdf.set_fill_color(*SUCCESS)
    pdf.set_text_color(*WHITE)
    pdf.set_font('Helvetica', 'B', 14)
    pdf.cell(0, 10, "  MASTER OVERRIDE CODE:   " + master_code_blanks(len(ROOMS)), new_x="LMARGIN", new_y="NEXT", fill=True)
    pdf.ln(5)

    pdf.set_text_color(*GRAY_HEADER)
    pdf.set_font('Helvetica', 'I', 10)
    pdf.cell(0, 6, "Did you escape? Circle:    YES  /  NO       How confident are you in your answers?  1  2  3  4  5", new_x="LMARGIN", new_y="NEXT", align='C')

    out = str(PRODUCT.output_path("recording_sheet"))
    pdf.output(out)
    print(f"Saved: {out} ({pdf.page_no()} pages)")


def build_printable_version():
    pdf = EscapeRoomPDF(title=f"Printable Escape Room — {PRODUCT.subtitle}")
    pdf._skip_first_header = True
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    # Cover page — long subtitles overflow a fixed 32pt cell; use title as hero when needed
    pdf.add_page()
    pdf.ln(30)
    pdf.set_text_color(*PRIMARY_DARK)
    pdf.set_font('Helvetica', 'B', 32)
    subtitle_clean = sanitize(PRODUCT.subtitle)
    if pdf.get_string_width(subtitle_clean) <= pdf.epw - 0.5:
        pdf.cell(0, 15, PRODUCT.subtitle, new_x="LMARGIN", new_y="NEXT", align='C')
    else:
        pdf.cell(0, 15, PRODUCT.title, new_x="LMARGIN", new_y="NEXT", align='C')
        pdf.ln(2)
        pdf.set_text_color(*PRIMARY_DARK)
        pdf.fitted_cell(PRODUCT.subtitle, 8, max_size=14, min_size=11, align='C')
    pdf.ln(3)
    pdf.set_font('Helvetica', 'B', 18)
    pdf.set_text_color(*PRIMARY)
    pdf.fitted_cell(
        f"{PRODUCT.grade} {PRODUCT.standards_framework} {PRODUCT.subject} Escape Room",
        10,
        max_size=18,
        min_size=12,
        align='C',
    )
    pdf.ln(10)
    pdf.set_font('Helvetica', '', 14)
    pdf.set_text_color(*TEXT_MEDIUM)
    for line in PRODUCT.tagline.splitlines():
        pdf.cell(0, 8, line, new_x="LMARGIN", new_y="NEXT", align='C')
    pdf.ln(15)
    pdf.set_font('Helvetica', 'B', 12)
    pdf.set_text_color(*ACCENT)
    room_labels = " | ".join([f"{r['icon']} {r['name']}" for r in ROOMS])
    pdf.cell(0, 8, room_labels, new_x="LMARGIN", new_y="NEXT", align='C')

    pdf._skip_first_header = False

    # Each room
    for room in ROOMS:
        # Room title page
        pdf.add_page()
        pdf.ln(5)
        pdf.set_font('Helvetica', 'B', 24)
        pdf.set_text_color(*PRIMARY_DARK)
        pdf.cell(0, 12, f"ROOM {room['number']}: {room['name'].upper()}", new_x="LMARGIN", new_y="NEXT", align='C')
        pdf.set_font('Helvetica', 'I', 12)
        pdf.set_text_color(*PRIMARY)
        pdf.cell(0, 7, room["standard_label"], new_x="LMARGIN", new_y="NEXT", align='C')
        pdf.ln(5)
        pdf.set_font('Helvetica', '', 12)
        pdf.set_text_color(*GRAY_LABEL)
        pdf.multi_cell(0, 7, room["intro"], new_x="LMARGIN", new_y="NEXT", align='C')
        pdf.ln(10)

        # Challenges
        for i, ch in enumerate(room["challenges"]):
            if pdf.get_y() > 200:
                pdf.add_page()

            pdf.set_draw_color(*PRIMARY)
            pdf.line(10, pdf.get_y(), 200, pdf.get_y())
            pdf.ln(3)

            pdf.set_font('Helvetica', 'B', 14)
            pdf.set_text_color(*PRIMARY_DARK)
            pdf.cell(0, 8, f"Challenge {ch['id']} ({ch['standard']})", new_x="LMARGIN", new_y="NEXT")

            pdf.set_font('Helvetica', 'I', 9)
            pdf.set_text_color(*GRAY_MUTED)
            pdf.cell(0, 5, f"Practice: {ch['practice']}  |  Crosscutting: {ch['crosscut']}", new_x="LMARGIN", new_y="NEXT")
            pdf.ln(3)

            pdf.set_font('Helvetica', '', 12)
            pdf.set_text_color(*TEXT_DARK)
            pdf.multi_cell(0, 6, ch["question"], new_x="LMARGIN", new_y="NEXT")
            pdf.ln(3)

            if getattr(PRODUCT, "challenge_layout", "card") == "scene_overlay":
                from image_paths import accepted_scene_still
                from product import PRODUCT_ROOT
                still = accepted_scene_still(PRODUCT_ROOT, ch["id"])
                if still.is_file():
                    if pdf.get_y() > 160:
                        pdf.add_page()
                    pdf.image(str(still), w=90)
                    pdf.ln(3)

            for choice in ch["choices"]:
                pdf.set_font('Helvetica', '', 11)
                pdf.cell(8)
                pdf.multi_cell(0, 6, choice, new_x="LMARGIN", new_y="NEXT")
                pdf.ln(1)

            pdf.ln(3)

        # Room code check page
        if pdf.get_y() > 220:
            pdf.add_page()
        pdf.ln(5)
        pdf.set_draw_color(*ACCENT)
        pdf.set_fill_color(*ACCENT)
        pdf.set_text_color(*WHITE)
        code_len = len(room["code"])
        seq = " -> ".join(c["id"] for c in room["challenges"])
        # Short label + blanks must fit epw (full "challenge order:" line clips the last ___)
        lock_line = f"  ROOM {room['number']} DIGIT LOCK ({seq}):" + (" ___ " * code_len)
        pdf.fitted_cell(lock_line, 10, max_size=14, min_size=10, align="L", fill=True)
        pdf.ln(2)
        pdf.set_font('Helvetica', 'I', 10)
        pdf.set_text_color(*GRAY_HEADER)
        pdf.multi_cell(
            0, 6,
            "Finish every challenge in this room first. Then ONE check-in: show your circled letters in order ("
            + ", ".join(c["id"] for c in room["challenges"])
            + "). Your teacher gives one digit per letter YOU chose. Write them left to right and compare to the "
            "room code on the slides. If the string does not match, fix your answers and check in again.",
            new_x="LMARGIN", new_y="NEXT",
        )
        pdf.ln(5)

    # Final page - Master Override
    pdf.add_page()
    pdf.ln(20)
    pdf.set_font('Helvetica', 'B', 26)
    pdf.set_text_color(*SUCCESS)
    pdf.cell(0, 12, "MASTER OVERRIDE", new_x="LMARGIN", new_y="NEXT", align='C')
    pdf.set_font('Helvetica', 'B', 16)
    pdf.set_text_color(*PRIMARY_DARK)
    pdf.cell(0, 10, "FINAL UNLOCK", new_x="LMARGIN", new_y="NEXT", align='C')
    pdf.ln(10)
    pdf.set_font('Helvetica', '', 13)
    pdf.set_text_color(*GRAY_LABEL)
    pdf.cell(0, 8, all_rooms_unlock_line(len(ROOMS)), new_x="LMARGIN", new_y="NEXT", align='C')
    pdf.ln(10)

    for room in ROOMS:
        pdf.set_font('Helvetica', 'B', 12)
        pdf.set_text_color(*PRIMARY_DARK)
        code_len = len(room["code"])
        pdf.cell(0, 9, f"Room {room['number']} ({room['name']}):  " + "  ___  " * code_len, new_x="LMARGIN", new_y="NEXT", align='C')
        pdf.ln(2)

    pdf.ln(8)
    pdf.set_fill_color(*SUCCESS)
    pdf.set_text_color(*WHITE)
    pdf.set_font('Helvetica', 'B', 14)
    pdf.cell(0, 12, "  MASTER CODE:   " + master_code_blanks(len(ROOMS)), new_x="LMARGIN", new_y="NEXT", fill=True, align='C')

    out = str(PRODUCT.output_path("printable"))
    pdf.output(out)
    print(f"Saved: {out} ({pdf.page_no()} pages)")


if __name__ == "__main__":
    build_teacher_guide()
    build_recording_sheet()
    build_printable_version()
