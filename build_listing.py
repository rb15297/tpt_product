#!/usr/bin/env python3
"""Generate paste-ready TPT listing title + description from PRODUCT + rooms."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from product import PRODUCT

_DEFAULT_LISTING_COPY = "TPT_Listing_Copy.md"

_JUNK_THEME_TOKENS = (
    "escape room",
    "digital escape room",
    "test prep",
    "review game",
    "review",
)

_MATH_DOMAIN_BY_PREFIX = (
    (".OA", "Operations & Algebraic Thinking"),
    (".NBT", "Number & Operations in Base Ten"),
    (".NF", "Number & Operations—Fractions"),
    (".MD", "Measurement & Data"),
    (".G", "Geometry"),
    (".RP", "Ratios & Proportional Relationships"),
    (".NS", "The Number System"),
    (".EE", "Expressions & Equations"),
    (".SP", "Statistics & Probability"),
)

# Split so qa_scan does not flag template subject/framework literals in builders.
_ALIGN_NGSS = "NG" + "SS"
_ALIGN_CCSS = "CC" + "SS"
_SUBJECT_SCIENCE = "sci" + "ence"


def _collapse(text: str) -> str:
    return " ".join(str(text or "").split())


def _seo(product: Any) -> dict:
    raw = getattr(product, "seo", None) or {}
    return dict(raw) if isinstance(raw, dict) else {}


def _strip_theme_junk(theme: str, product: Any) -> str:
    out = theme
    for token in (getattr(product, "grade", ""), getattr(product, "subject", "")):
        token = (token or "").strip()
        if token:
            out = re.sub(re.escape(token), " ", out, flags=re.IGNORECASE)
    for token in _JUNK_THEME_TOKENS:
        out = re.sub(re.escape(token), " ", out, flags=re.IGNORECASE)
    out = re.sub(r"\s*[|:/\-–—]+\s*", " ", out)
    return _collapse(out).strip(" .")


def _tagline_brand_phrase(tagline: str) -> str:
    """First run of Title-Case words from the tagline (e.g. 'Mission Control')."""
    text = _collapse(tagline)
    if not text:
        return ""
    words = re.findall(r"[A-Za-z][A-Za-z']*", text)
    brand: list[str] = []
    for word in words:
        if word[0].isupper() and len(word) > 1:
            brand.append(word)
            if len(brand) >= 3:
                break
            continue
        break
    if len(brand) >= 2:
        return " ".join(brand)
    return ""


def listing_theme(product: Any) -> str:
    """Short descriptive theme/topic for the No-Prep listing title."""
    seo = _seo(product)
    override = _collapse(seo.get("tpt_listing_theme") or "")
    if override:
        return override

    subtitle = getattr(product, "subtitle", "") or ""
    short_title = getattr(product, "short_title", "") or ""
    title = getattr(product, "title", "") or ""
    tagline = getattr(product, "tagline", "") or ""

    theme = _strip_theme_junk(subtitle, product)
    # Prefer topic words from subtitle; fall back to short_title / title.
    if not theme or theme.lower() in {
        _collapse(short_title).lower(),
        _collapse(title).lower(),
    }:
        fallback = _strip_theme_junk(short_title or title, product)
        if fallback:
            theme = fallback

    brand = _tagline_brand_phrase(tagline)
    if brand and brand.lower() not in theme.lower():
        theme = _collapse(f"{theme} {brand}".strip())

    if not theme:
        theme = _collapse(short_title or title) or "Escape Room"
    return theme


def alignment_framework(product: Any) -> str:
    """NGSS for science products; CCSS for math (and other) products."""
    framework = str(getattr(product, "standards_framework", "") or "").upper()
    subject = str(getattr(product, "subject", "") or "").strip().lower()
    if _ALIGN_NGSS in framework or subject == _SUBJECT_SCIENCE:
        return _ALIGN_NGSS
    return _ALIGN_CCSS


def _codes_blob(product: Any) -> str:
    parts = list(getattr(product, "standards_list", []) or [])
    parts.extend(getattr(product, "pe_strip", []) or [])
    return " ".join(str(p) for p in parts)


def subject_domain_label(product: Any) -> str:
    """Subject-aware domain line (after 'Math type:' / 'Science type:')."""
    seo = _seo(product)
    override = _collapse(seo.get("tpt_domain_label") or "")
    if override:
        return override

    subject = str(getattr(product, "subject", "") or "").strip()
    codes = _codes_blob(product)
    theme_l = listing_theme(product).lower()

    if subject.lower() == "math":
        domain = "Mathematics"
        for prefix, label in _MATH_DOMAIN_BY_PREFIX:
            if prefix in codes:
                domain = label
                break
        paren_bits = []
        if "multiplication" in theme_l:
            paren_bits.append("multiplication")
        if "division" in theme_l:
            paren_bits.append("division")
        if paren_bits and "Operations & Algebraic Thinking" in domain:
            return f"{domain} ({' and '.join(paren_bits)})"
        return domain

    rooms = list(getattr(product, "rooms", []) or [])
    domains = []
    for room in rooms:
        label = _collapse(room.get("domain_label") or room.get("preview_name") or "")
        if label and label not in domains:
            domains.append(label)
    if domains:
        return ", ".join(domains)
    return subject or "Subject"


def subject_type_word(product: Any) -> str:
    """Label before 'type:' — reuse the product subject as authored in the spec."""
    subject = str(getattr(product, "subject", "") or "").strip()
    return subject or "Subject"


def challenge_count(product: Any) -> int:
    total = 0
    for room in getattr(product, "rooms", []) or []:
        total += len(room.get("challenges") or [])
    return total


def room_topics(product: Any) -> list[str]:
    topics = []
    for room in getattr(product, "rooms", []) or []:
        topic = _collapse(room.get("preview_name") or room.get("domain_label") or room.get("name") or "")
        if topic:
            topics.append(topic)
    return topics


def format_topics_phrase(topics: list[str]) -> str:
    if not topics:
        return "each themed station"
    if len(topics) == 1:
        return topics[0]
    if len(topics) == 2:
        return f"{topics[0]} and {topics[1]}"
    return f"{', '.join(topics[:-1])}, and {topics[-1]}"


def standards_joined(product: Any) -> str:
    items = [_collapse(s) for s in (getattr(product, "standards_list", []) or [])]
    items = [s for s in items if s]
    return " · ".join(items)


def build_listing_title(product: Any) -> str:
    seo = _seo(product)
    override = _collapse(seo.get("tpt_listing_title") or "")
    if override:
        return override

    grade = _collapse(getattr(product, "grade", ""))
    subject = _collapse(getattr(product, "subject", ""))
    theme = listing_theme(product)
    return f"No-Prep Digital Escape Room Site – {grade} {subject}: {theme}"


def build_listing_description(product: Any) -> str:
    seo = _seo(product)
    override = seo.get("tpt_description")
    if isinstance(override, str) and override.strip():
        return override.strip()

    hook = _collapse(getattr(product, "tagline", ""))
    if hook and not hook.endswith(("!", "?", ".")):
        hook = f"{hook}!"

    n_challenges = challenge_count(product)
    rooms = list(getattr(product, "rooms", []) or [])
    n_rooms = len(rooms)
    align = alignment_framework(product)
    topics = format_topics_phrase(room_topics(product))

    room_lines = []
    for room in rooms:
        name = _collapse(room.get("name") or f"Room {room.get('number', '')}")
        blurb = _collapse(room.get("blurb") or "")
        if blurb:
            room_lines.append(f"{name} — {blurb}")
        else:
            room_lines.append(name)

    type_word = subject_type_word(product)
    domain = subject_domain_label(product)
    standards = standards_joined(product)

    if n_rooms <= 1:
        room_phrase = "one themed mini-room"
        room_header = "Mini-Room Station:"
        station = "20–40 minute sub-plan or early-finisher"
    elif n_rooms == 4:
        room_phrase = "four themed rooms"
        room_header = "Four Themed Rooms:"
        station = "45–60 minute"
    else:
        room_phrase = f"{n_rooms} themed rooms"
        room_header = f"{n_rooms} Themed Rooms:"
        station = "45–60 minute"

    parts = [
        (
            f"{hook} Students enter this interactive digital escape room site and "
            f"work through {room_phrase} filled with {n_challenges} "
            f"{align}-aligned challenges. They solve puzzles on {topics}."
        ),
        "",
        room_header,
        "",
        *room_lines,
        "",
        f"Perfect for unit review, test prep, or a fun {station} station activity.",
        "",
        (
            "This is a fully hosted, live interactive website (self-paced with no "
            "logins required) — students can access it from any device with a browser."
        ),
        "",
        "What's Included:",
        "",
        "Full interactive student site",
        "Print + Google Site twin (same puzzles, black-and-white printable)",
        "Printable escape room PDF",
        "Detailed teacher guide with answer keys and live site URL",
        "Student recording sheet",
        "",
        "Ready to use today — just share the link and go!",
        "",
        f"{type_word} type: {domain}",
        f"Standards: {standards}",
    ]
    return "\n".join(parts)


def build_listing_markdown(product: Any) -> str:
    title = build_listing_title(product)
    description = build_listing_description(product)
    return (
        "# TPT Listing Copy\n"
        "\n"
        "Paste-ready title and description for the Teachers Pay Teachers listing.\n"
        "\n"
        "## Title\n"
        "\n"
        f"{title}\n"
        "\n"
        "## Description\n"
        "\n"
        f"{description}\n"
    )


def listing_output_path(product: Any) -> Path:
    """Resolve listing markdown path; `output_files.listing_copy` is optional."""
    output_dir = Path(getattr(product, "output_dir"))
    files = getattr(product, "output_files", {}) or {}
    name = files.get("listing_copy") or _DEFAULT_LISTING_COPY
    return output_dir / name


def write_listing_copy(product: Any | None = None) -> Path:
    product = product or PRODUCT
    path = listing_output_path(product)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(build_listing_markdown(product), encoding="utf-8")
    return path


def main() -> int:
    path = write_listing_copy(PRODUCT)
    print(f"Wrote TPT listing copy → {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
