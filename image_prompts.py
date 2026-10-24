"""Build image-generation prompts from PRODUCT (no I/O, no API calls)."""

import re

STYLE_ID = "flat_educational_hybrid"

STYLE_PREAMBLE = (
    "Flat educational vector illustration, clean shapes, bold simple colors, "
    "diverse elementary and middle-school students investigating in a science-lab "
    "escape-room setting, collaborative problem-solving energy, no photorealism, "
    "no 3D render, no cinematic lighting. "
    "No students wearing headscarves, burkas, or hijabs. "
    "Absolutely no text, letters, numbers, logos, watermarks, captions, or UI in the image."
)


def _sanitize_tagline(tagline: str) -> str:
    return " ".join(str(tagline or "").split())


def _theme_cues(theme_icons: str) -> str:
    """Turn theme_icons into subject cues without dumping raw emoji noise."""
    raw = str(theme_icons or "")
    # Drop emoji / symbols; keep words and separators
    cleaned = "".join(ch if (ch.isalnum() or ch in " •/-_,.") else " " for ch in raw)
    return " ".join(cleaned.split())


def build_hero_prompt(product) -> str:
    """Return the full hero scene prompt for the product (scene art only)."""
    images = getattr(product, "images", None) or {}
    extra = str(images.get("hero_prompt_extra") or "").strip()
    rooms = list(getattr(product, "rooms", []) or [])
    room_bits = []
    for room in rooms:
        name = room.get("preview_name") or room.get("name") or f"Room {room.get('number')}"
        domain = room.get("domain_label") or ""
        blurb = " ".join(str(room.get("blurb") or "").split())
        bit = f"{name}"
        if domain:
            bit += f" ({domain})"
        if blurb:
            bit += f": {blurb}"
        room_bits.append(bit)
    rooms_clause = "; ".join(room_bits) if room_bits else "themed investigation stations"

    title = getattr(product, "short_title", None) or getattr(product, "subtitle", "") or "product"
    grade = getattr(product, "grade", "")
    subject = getattr(product, "subject", "")
    tagline = _sanitize_tagline(getattr(product, "tagline", ""))
    themes = _theme_cues(getattr(product, "theme_icons", ""))

    grade_subject = " ".join(p for p in (grade, subject) if p).strip()
    parts = [
        STYLE_PREAMBLE,
        f"Product theme: {title}.",
        f"Grade band / subject: {grade_subject}." if grade_subject else "",
        f"Story hook: {tagline}." if tagline else "",
        f"Subject cues: {themes}." if themes else "",
        f"Show students working through these room themes: {rooms_clause}.",
        "Single cohesive hero scene, square composition, leave some darker lower/foreground "
        "space suitable for later text overlay (but draw no text yourself).",
    ]
    if extra:
        parts.append(extra)
    return " ".join(p for p in parts if p)


OVERLAY_INDEX_LAYOUT = (
    "Wide horizontal 16:9 establishing shot for a scene-overlay index page. "
    "Main action and detail in the LEFT two-thirds; keep the RIGHT third "
    "slightly quieter (simpler wall, softer lighting, less clutter) for a "
    "frosted text pane overlay. Straight-on wide lab view — key props visible "
    "without extreme close crop. Not a square composition. "
)


def build_index_hero_wide_prompt(product) -> str:
    """16:9 overlay index background; match hero_square + room1 when referenced."""
    images = getattr(product, "images", None) or {}
    extra = str(images.get("hero_prompt_extra") or "").strip()
    rooms = list(getattr(product, "rooms", []) or [])
    room_bits = []
    for room in rooms:
        name = room.get("preview_name") or room.get("name") or f"Room {room.get('number')}"
        domain = room.get("domain_label") or ""
        blurb = " ".join(str(room.get("blurb") or "").split())
        bit = f"{name}"
        if domain:
            bit += f" ({domain})"
        if blurb:
            bit += f": {blurb}"
        room_bits.append(bit)
    rooms_clause = "; ".join(room_bits) if room_bits else "themed investigation stations"

    title = getattr(product, "short_title", None) or getattr(product, "subtitle", "") or "product"
    grade = getattr(product, "grade", "")
    subject = getattr(product, "subject", "")
    tagline = _sanitize_tagline(getattr(product, "tagline", ""))
    themes = _theme_cues(getattr(product, "theme_icons", ""))
    grade_subject = " ".join(p for p in (grade, subject) if p).strip()

    parts = [
        STYLE_PREAMBLE,
        OVERLAY_INDEX_LAYOUT,
        f"Product theme: {title}.",
        f"Grade band / subject: {grade_subject}." if grade_subject else "",
        f"Story hook: {tagline}." if tagline else "",
        f"Subject cues: {themes}." if themes else "",
        f"One cohesive lab showing these room themes together: {rooms_clause}.",
        "Match the reference hero_square.png and room1.png style exactly when provided "
        "(same art style, palette, characters, furniture).",
    ]
    if extra:
        parts.append(extra)
    return " ".join(p for p in parts if p)


def build_room_prompt(product, room: dict) -> str:
    """Scene art for one escape-room station (no spoilers, no text in image)."""
    title = getattr(product, "short_title", None) or getattr(product, "subtitle", "") or "product"
    tagline = _sanitize_tagline(getattr(product, "tagline", ""))
    themes = _theme_cues(getattr(product, "theme_icons", ""))
    name = room.get("name") or room.get("preview_name") or "investigation station"
    domain = room.get("domain_label") or ""
    blurb = " ".join(str(room.get("blurb") or "").split())
    parts = [
        STYLE_PREAMBLE,
        f"Product theme: {title}.",
        f"Story hook: {tagline}." if tagline else "",
        f"Subject cues: {themes}." if themes else "",
        f"Focus on this single room station: {name}.",
        f"Science domain focus: {domain}." if domain else "",
        f"Visual idea: {blurb}." if blurb else "",
        "Wide horizontal composition suitable for a web banner, students collaborating at this station only, "
        "leave a little darker space at the bottom edge (draw no text yourself).",
    ]
    return " ".join(p for p in parts if p)


def build_celebration_prompt(product) -> str:
    """Shared unlock-success celebration scene (no text in image)."""
    title = getattr(product, "short_title", None) or getattr(product, "subtitle", "") or "product"
    tagline = _sanitize_tagline(getattr(product, "tagline", ""))
    themes = _theme_cues(getattr(product, "theme_icons", ""))
    parts = [
        STYLE_PREAMBLE,
        f"Product theme: {title}.",
        f"Story hook: {tagline}." if tagline else "",
        f"Subject cues: {themes}." if themes else "",
        f"Celebration moment: diverse students cheer as {title} systems come back online — "
        "lights and panels restore, joyful teamwork energy, unlocked progress feel.",
        "Square or slightly wide composition, warm triumphant lighting, no fireworks letters, draw no text yourself.",
    ]
    return " ".join(p for p in parts if p)


class ScenePromptError(ValueError):
    """A scene prompt asked the image model to redraw a counted outcome."""


_DIGIT = re.compile(r"\d")
_NUMBER_WORD = re.compile(
    r"\b(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|"
    r"thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|"
    r"thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand)\b",
    re.IGNORECASE,
)

ROOM_STILL_LOCK = (
    "One establishing shot of a single room. Lock the camera, the students, "
    "and the large props. Show the kind of activity. Leave every count, "
    "equation, and answer in the question pane. "
    "Put one plain wooden tray in the left two-thirds. That tray holds a "
    "single placeholder object. Later edits replace only that object. "
    "Wide 16:9. Main action in the LEFT two-thirds; keep the RIGHT third "
    "quieter for a frosted question pane."
)

CHALLENGE_EDIT_LOCK = (
    "Match the reference image EXACTLY: same camera, same students, same "
    "large props, same palette. Change only the one prop described below, "
    "on the wooden tray in the left two-thirds. Do not redraw the room. "
    "Absolutely no text, letters, numbers, logos, watermarks, or UI."
)


def _place_line(text: str, label: str) -> str:
    cleaned = " ".join(str(text or "").split())
    if not cleaned:
        raise ScenePromptError(f"{label} is empty")
    if _DIGIT.search(cleaned) or _NUMBER_WORD.search(cleaned):
        raise ScenePromptError(
            f"{label} must not include counts or numerals; the question pane holds the numbers"
        )
    return cleaned


def challenge_ids_for_room(n: int, letters: str = "ABCD") -> list[str]:
    """Challenge still ids that share one room image (1A–1D, 2A–2D, ...)."""
    room = int(n)
    if room < 1:
        raise ScenePromptError(f"Room number must be positive, got {n!r}")
    if not letters or any(len(letter) != 1 or not letter.isalpha() for letter in letters):
        raise ScenePromptError(f"Challenge letters must be single letters, got {letters!r}")
    return [f"{room}{letter.upper()}" for letter in letters]


def build_room_still_prompt(setting: str) -> str:
    """One locked establishing shot. Each clue then edits the tray object."""
    place = _place_line(setting, "Room still")
    return " ".join((STYLE_PREAMBLE, ROOM_STILL_LOCK, f"Room: {place}."))


def build_challenge_edit_prompt(prop_delta: str) -> str:
    """Edit the room still. Pass that still as the reference image. One prop, no counts."""
    delta = _place_line(prop_delta, "Prop edit")
    return " ".join((CHALLENGE_EDIT_LOCK, f"Prop change: {delta}."))


def build_tray_edit_prompt(placeholder: str, replacement: str, unchanged: str) -> str:
    """Swap the one object on the wooden tray. Pass the room still as the reference image."""
    slot = _place_line(placeholder, "Tray placeholder")
    prop = _place_line(replacement, "Tray replacement")
    keep = _place_line(unchanged, "Unchanged parts")
    delta = (
        f"On the wooden tray only, replace the {slot} with {prop}. "
        f"Leave the tray, {keep}, and the quiet right wall unchanged"
    )
    return build_challenge_edit_prompt(delta)


def build_final_prompt(product) -> str:
    """Master / final escape celebration scene (no text in image)."""
    title = getattr(product, "short_title", None) or getattr(product, "subtitle", "") or "product"
    tagline = _sanitize_tagline(getattr(product, "tagline", ""))
    themes = _theme_cues(getattr(product, "theme_icons", ""))
    parts = [
        STYLE_PREAMBLE,
        f"Product theme: {title}.",
        f"Story hook: {tagline}." if tagline else "",
        f"Subject cues: {themes}." if themes else "",
        f"Grand finale escape: {title} is fully restored — every station lit, "
        "diverse students high-five and cheer in a triumphant full-team victory bigger than a single room unlock.",
        "Wide horizontal composition suitable for a finale banner, warm triumphant lighting, draw no text yourself.",
    ]
    return " ".join(p for p in parts if p)
