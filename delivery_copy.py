"""Shared pedagogy copy for slide, site, and PDF builders.

PPTX path keeps teacher digit check-in. Google Site path is self-paced
(hashed letter-trail unlock). Teacher Guide closer lives here so the TPT
review ask stays consistent. Builders import strings from here so tone
stays aligned where the formats overlap.
"""

def mission_blurb(n_rooms: int) -> str:
    """Student mission line; 1-room minis vs multi-room year series."""
    if n_rooms <= 1:
        return (
            "Work through this mini-room. Finish every challenge, "
            "then unlock to escape!"
        )
    return (
        f"Work through all {n_rooms} rooms. Finish every challenge per room, "
        "then unlock to move on!"
    )


def site_how_to_time(n_rooms: int) -> str:
    """Pacing tip; minis are sub-plan length."""
    if n_rooms <= 1:
        return (
            "You have 20-40 minutes to escape. "
            "Read every answer choice before deciding!"
        )
    return (
        "You have 45-60 minutes to escape. "
        "Read every answer choice before deciding!"
    )


def all_rooms_unlock_line(n_rooms: int) -> str:
    """Final-unlock instruction. Room count follows len(ROOMS)."""
    n = max(int(n_rooms), 1)
    noun = "room" if n == 1 else "rooms"
    return f"Enter the codes from all {n} {noun} to unlock the lab!"


def master_code_blanks(n_rooms: int) -> str:
    """One blank per room for the printable master-code line."""
    n = max(int(n_rooms), 1)
    return " - ".join("_______" for _ in range(n))


def site_unlock_prompt(is_last_room: bool) -> str:
    """Unlock copy; last room opens the finale instead of the next room."""
    tail = "opens the finale." if is_last_room else "opens the next room."
    return (
        "You finished every challenge in this room. "
        "Tap Unlock to check your answers. "
        f"Success reveals the room code and {tail}"
    )


# Shared across formats (4-room default kept for import compatibility)
TITLE_MISSION_BLURB = mission_blurb(4)

TIME_TIP_LINES = [
    ("⏱️ You have 45-60 minutes to escape!", True, 20),
    ("💡 Tip: Read EVERY answer choice before deciding!", True, 16),
]

# PPTX — teacher check-in / digit handoff
PPTX_HOW_TO_LINES = [
    ("1️⃣  READ each challenge carefully.", False, 18),
    ("2️⃣  DISCUSS with your team and choose the best answer.", False, 18),
    ("3️⃣  RECORD each choice (A–D) on the RECORDING SHEET for EVERY challenge in the room.", False, 18),
    ("4️⃣  Complete ALL challenges IN THIS ROOM before any teacher check-in.", False, 18),
    ("5️⃣  Check in ONCE with your TEACHER — show letters for EVERY challenge IN ORDER.", False, 18),
    ("6️⃣  For EACH challenge, your teacher gives ONE digit that matches YOUR CHOSEN letter (Teacher Guide).", False, 17),
    ("7️⃣  Write those digits in challenge order → go to the ROOM CODE slide → enter them and compare.", False, 17),
    ("✅ MATCH = room unlocked. ❌ NO MATCH = fix missed items, revise your sheet, check in AGAIN for new digits!", False, 16),
    ("", False, 10),
    *TIME_TIP_LINES,
]

PPTX_CHALLENGE_FOOTER = (
    "📝 Record EVERY letter — one check-in yields one digit per answer you picked for this whole room."
)

# Google Site — self-paced
SITE_HOW_TO_LINES = [
    "Read each challenge carefully.",
    "Discuss with your team and tap the best answer (A–D).",
    "Complete every challenge in the room — your choices are saved automatically.",
    "Open the room unlock page. If your answers are right, the room unlocks!",
    "If unlock fails, go back, revise answers, and try again.",
]

SITE_HOW_TO_TIME = site_how_to_time(4)

SITE_UNLOCK_PROMPT = site_unlock_prompt(False)

SITE_UNLOCK_FAIL = "Not yet — check your answers and try again."
SITE_UNLOCK_SUCCESS = "Room unlocked!"

# Teacher Guide closer — last section of every Teacher Guide PDF
TPT_REVIEW_ASK = (
    "Enjoyed this escape room? If this resource saved you prep time, "
    "please leave a quick review on Teachers Pay Teachers. Your feedback "
    "helps other teachers find no-prep digital escape rooms. Thank you "
    "for supporting classroom-ready science and math games."
)
