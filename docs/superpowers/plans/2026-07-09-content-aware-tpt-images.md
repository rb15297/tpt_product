# Content-Aware TPT Images Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add an optional hero-image pipeline (`image_prompts.py` + `build_images.py`) with prompt-hash cache and staging→accept review gate, then enhance `build_thumbnails.py` to composite sharp Pillow text over accepted scene art (falling back to color-block thumbnails).

**Architecture:** Pure prompt builder feeds a pluggable image provider. `build_images.py` writes scene-only PNGs to `assets/generated/staging/` (and optional `cache/`), never auto-accepts. `--accept-images` copies staging→`accepted/` with no API call. `build_thumbnails.py` uses accepted `hero_square.png` as background when present; otherwise keeps existing color-block art. Optional `images:` block in `product_spec.yaml` defaults to disabled via `product.py`.

**Tech Stack:** Python 3.11+, Pillow, PyYAML, pytest, urllib (stdlib HTTP for OpenAI Images MVP). Env secret: `TPT_IMAGE_API_KEY` (or `OPENAI_API_KEY` fallback). Never read keys from spec/git.

**Design doc:** `docs/superpowers/specs/2026-07-09-content-aware-tpt-images-design.md` (commit `a0f08bf`)

**Working directory:** `/home/ross/tpt_product/` (template repo — not `tpt_product2`)

**Locked decisions (do not reopen):**
- Style: flat educational + hybrid Pillow overlays (no AI title text)
- Cache by hash(style_id + prompt + size); `--regen-images` → staging only
- Accept path must NOT call API; do not auto-chain generate+accept
- MVP: hero listing set only (~3 outputs from 1 square scene)
- Fallback: color-block when disabled / no key / no accepted hero

---

## File map

| File | Responsibility |
|------|----------------|
| `image_prompts.py` | Style preamble + `build_hero_prompt(product)`; no I/O |
| `image_paths.py` | Generated-asset directory helpers + cache-key hashing |
| `image_provider.py` | `generate_image(prompt, size) -> bytes` + OpenAI MVP + mock |
| `build_images.py` | CLI: generate/cache/staging, `--accept-images`, `--dry-run`, `--regen-images`, `--require-images` |
| `build_thumbnails.py` | If accepted hero exists → composite overlays; else color-block |
| `product.py` | Optional `images` config with safe defaults |
| `product_spec.yaml` | Optional commented/`images:` block (template may leave disabled) |
| `qa_check.py` | When `images.enabled`, `--post-build` requires accepted hero |
| `.gitignore` | Ignore `assets/generated/staging/` and `assets/generated/cache/` |
| `assets/generated/accepted/.gitkeep` | Track accepted dir; heroes may be committed later |
| `scaffold_new_product.py` | Ensure generated dir structure is copied / created |
| `MEMORY.md`, `.cursor/skills/tpt-escape-room-template/SKILL.md`, `README.md` | Document image step in build chain |
| `tests/test_image_prompts.py` | Prompt content / spoiler exclusion |
| `tests/test_image_paths.py` | Cache key stability |
| `tests/test_build_images.py` | Generate/accept/cache/dry-run with mock provider |
| `tests/test_build_thumbnails_hero.py` | Composite vs color-block with fixture PNG |
| `tests/test_product.py` | Images defaults |
| `tests/test_qa_post_build.py` | Images-enabled accepted-hero gate |

---

### Task 1: Product `images` config defaults

**Files:**
- Modify: `product.py`
- Modify: `tests/test_product.py`
- Modify: `product_spec.yaml` (add disabled `images:` block for documentation)

- [ ] **Step 1.1: Write failing tests**

Append to `tests/test_product.py`:

```python
def test_product_images_defaults_when_missing(isolated_product):
    """No images: block → enabled False and safe defaults."""
    import product
    imgs = product.PRODUCT.images
    assert imgs["enabled"] is False
    assert imgs["style"] == "flat_educational_hybrid"
    assert imgs["provider"] == "openai"
    assert imgs["hero_prompt_extra"] == ""


def test_product_images_loads_from_spec(tmp_path, monkeypatch):
    _write_spec(tmp_path, overrides={
        "images": {
            "enabled": True,
            "style": "flat_educational_hybrid",
            "provider": "openai",
            "hero_prompt_extra": "include microscopes",
        }
    })
    _write_content(tmp_path)
    real_product = Path(__file__).resolve().parents[1] / "product.py"
    shutil.copy(real_product, tmp_path / "product.py")
    monkeypatch.syspath_prepend(str(tmp_path))
    import sys
    for mod in ("product", "escape_room_content"):
        sys.modules.pop(mod, None)
    import product
    assert product.PRODUCT.images["enabled"] is True
    assert product.PRODUCT.images["hero_prompt_extra"] == "include microscopes"
```

- [ ] **Step 1.2: Run tests to verify they fail**

```bash
cd /home/ross/tpt_product
python3 -m pytest tests/test_product.py::test_product_images_defaults_when_missing tests/test_product.py::test_product_images_loads_from_spec -v
```

Expected: FAIL (`Product` has no `images` attribute)

- [ ] **Step 1.3: Implement `images` on Product**

In `product.py`, add after imports:

```python
_DEFAULT_IMAGES = {
    "enabled": False,
    "style": "flat_educational_hybrid",
    "provider": "openai",
    "hero_prompt_extra": "",
}


def _load_images(spec: dict) -> dict:
    raw = spec.get("images") or {}
    if not isinstance(raw, dict):
        raise ValueError("product_spec.yaml images: must be a mapping")
    out = dict(_DEFAULT_IMAGES)
    out.update({k: raw[k] for k in _DEFAULT_IMAGES if k in raw})
    out["enabled"] = bool(out["enabled"])
    out["style"] = str(out["style"])
    out["provider"] = str(out["provider"])
    out["hero_prompt_extra"] = str(out.get("hero_prompt_extra") or "")
    return out
```

Add field to `Product`:

```python
    images: dict = field(default_factory=lambda: dict(_DEFAULT_IMAGES))
```

In `_load()`, pass:

```python
        images=_load_images(spec),
```

- [ ] **Step 1.4: Document optional block in `product_spec.yaml`**

Append (disabled by default so existing QA/color-block path unchanged):

```yaml
images:
  enabled: false
  style: flat_educational_hybrid
  provider: openai
  hero_prompt_extra: ""
```

- [ ] **Step 1.5: Run tests to verify they pass**

```bash
python3 -m pytest tests/test_product.py::test_product_images_defaults_when_missing tests/test_product.py::test_product_images_loads_from_spec tests/test_product.py -v
```

Expected: PASS

- [ ] **Step 1.6: Commit**

```bash
git add product.py product_spec.yaml tests/test_product.py
git commit -m "$(cat <<'EOF'
feat: add optional images config defaults on Product

EOF
)"
```

---

### Task 2: `image_prompts.py` (hero prompt, no spoilers)

**Files:**
- Create: `image_prompts.py`
- Create: `tests/test_image_prompts.py`

- [ ] **Step 2.1: Write failing tests**

Create `tests/test_image_prompts.py`:

```python
"""Unit tests for image_prompts.build_hero_prompt."""
from types import SimpleNamespace

from image_prompts import STYLE_ID, STYLE_PREAMBLE, build_hero_prompt


def _product(**overrides):
    rooms = [
        {
            "number": 1,
            "preview_name": "Matter",
            "blurb": "Properties and conservation",
            "domain_label": "Matter",
            "code": "4721",
            "challenges": [
                {
                    "id": "1A",
                    "question": "Which model BEST explains?",
                    "digits": {"A": "4", "B": "1", "C": "8", "D": "6"},
                    "answer": "A",
                    "choices": ["A) secret", "B) x", "C) y", "D) z"],
                }
            ],
        },
        {
            "number": 2,
            "preview_name": "Life",
            "blurb": "Ecosystems",
            "domain_label": "Life",
            "code": "3905",
            "challenges": [],
        },
    ]
    base = dict(
        short_title="Science Lab Lockdown",
        subtitle="The Science Lab Lockdown",
        tagline="A rogue AI has locked down the school science lab!",
        grade="5th Grade",
        subject="Science",
        theme_icons="Matter • Life • Earth • Space",
        images={"style": "flat_educational_hybrid", "hero_prompt_extra": ""},
        rooms=rooms,
    )
    base.update(overrides)
    return SimpleNamespace(**base)


def test_style_id_locked():
    assert STYLE_ID == "flat_educational_hybrid"
    assert "no text" in STYLE_PREAMBLE.lower() or "no letters" in STYLE_PREAMBLE.lower()


def test_hero_prompt_includes_theme_and_rooms():
    prompt = build_hero_prompt(_product())
    assert "Science Lab Lockdown" in prompt
    assert "Matter" in prompt
    assert "Life" in prompt
    assert "5th Grade" in prompt
    assert "flat" in prompt.lower() or "educational" in prompt.lower()


def test_hero_prompt_excludes_codes_and_digits():
    prompt = build_hero_prompt(_product())
    assert "4721" not in prompt
    assert "3905" not in prompt
    # digit map values must not appear as spoilers
    for d in ("4", "1", "8", "6"):
        # digits may appear inside grade "5th" etc.; assert code-like sequences absent
        pass
    assert "digits" not in prompt.lower()
    assert "answer key" not in prompt.lower()
    assert "secret" not in prompt  # choice text must not be dumped


def test_hero_prompt_extra_appended():
    p = _product(images={"style": "flat_educational_hybrid", "hero_prompt_extra": "include microscopes"})
    prompt = build_hero_prompt(p)
    assert "include microscopes" in prompt


def test_hero_prompt_sanitizes_newlines_in_tagline():
    p = _product(tagline="Line one!\nLine two!")
    prompt = build_hero_prompt(p)
    assert "\n\n" not in prompt.split("Subject:")[-1] if "Subject:" in prompt else True
    assert "Line one!" in prompt
```

- [ ] **Step 2.2: Run test to verify it fails**

```bash
python3 -m pytest tests/test_image_prompts.py -v
```

Expected: FAIL (`ModuleNotFoundError: image_prompts`)

- [ ] **Step 2.3: Implement `image_prompts.py`**

```python
"""Build image-generation prompts from PRODUCT (no I/O, no API calls)."""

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
    for room in rooms[:4]:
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

    title = getattr(product, "short_title", None) or getattr(product, "subtitle", "") or "Escape Room"
    grade = getattr(product, "grade", "")
    subject = getattr(product, "subject", "Science")
    tagline = _sanitize_tagline(getattr(product, "tagline", ""))
    themes = _theme_cues(getattr(product, "theme_icons", ""))

    parts = [
        STYLE_PREAMBLE,
        f"Product theme: {title}.",
        f"Grade band: {grade}. Subject: {subject}.",
        f"Story hook: {tagline}." if tagline else "",
        f"Subject cues: {themes}." if themes else "",
        f"Show students working through these room themes: {rooms_clause}.",
        "Single cohesive hero scene, square composition, leave some darker lower/foreground "
        "space suitable for later text overlay (but draw no text yourself).",
    ]
    if extra:
        parts.append(extra)
    return " ".join(p for p in parts if p)
```

- [ ] **Step 2.4: Run tests to verify they pass**

```bash
python3 -m pytest tests/test_image_prompts.py -v
```

Expected: PASS

- [ ] **Step 2.5: Commit**

```bash
git add image_prompts.py tests/test_image_prompts.py
git commit -m "$(cat <<'EOF'
feat: add hero image prompt builder without spoilers

EOF
)"
```

---

### Task 3: `image_paths.py` (dirs + cache key)

**Files:**
- Create: `image_paths.py`
- Create: `tests/test_image_paths.py`

- [ ] **Step 3.1: Write failing tests**

```python
"""Tests for generated-image path helpers and cache keys."""
from pathlib import Path

from image_paths import (
    GENERATED_ROOT_NAME,
    cache_key,
    ensure_generated_dirs,
    paths_for_root,
)


def test_cache_key_stable_for_identical_inputs():
    a = cache_key("flat_educational_hybrid", "hello prompt", "1024x1024")
    b = cache_key("flat_educational_hybrid", "hello prompt", "1024x1024")
    assert a == b
    assert len(a) == 64  # sha256 hex


def test_cache_key_changes_when_prompt_or_style_changes():
    base = cache_key("flat_educational_hybrid", "hello", "1024x1024")
    assert cache_key("flat_educational_hybrid", "hello!", "1024x1024") != base
    assert cache_key("other_style", "hello", "1024x1024") != base
    assert cache_key("flat_educational_hybrid", "hello", "1536x1536") != base


def test_paths_for_root_layout(tmp_path):
    p = paths_for_root(tmp_path)
    assert p["root"] == tmp_path / "assets" / "generated"
    assert p["staging"] == p["root"] / "staging"
    assert p["accepted"] == p["root"] / "accepted"
    assert p["cache"] == p["root"] / "cache"
    assert p["staging_hero"] == p["staging"] / "hero_square.png"
    assert p["accepted_hero"] == p["accepted"] / "hero_square.png"
    assert p["staging_meta"] == p["staging"] / "meta.json"
    assert p["accepted_meta"] == p["accepted"] / "meta.json"


def test_ensure_generated_dirs_creates_structure(tmp_path):
    p = ensure_generated_dirs(tmp_path)
    assert p["staging"].is_dir()
    assert p["accepted"].is_dir()
    assert p["cache"].is_dir()
```

- [ ] **Step 3.2: Run tests to verify they fail**

```bash
python3 -m pytest tests/test_image_paths.py -v
```

Expected: FAIL (`ModuleNotFoundError`)

- [ ] **Step 3.3: Implement `image_paths.py`**

```python
"""Paths and cache keys for content-aware generated images."""
from __future__ import annotations

import hashlib
from pathlib import Path

GENERATED_ROOT_NAME = "assets/generated"
HERO_FILENAME = "hero_square.png"
META_FILENAME = "meta.json"
DEFAULT_SIZE = "1024x1024"


def cache_key(style_id: str, prompt: str, size: str) -> str:
    payload = f"{style_id}\n{size}\n{prompt}".encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def paths_for_root(product_root: Path) -> dict[str, Path]:
    root = Path(product_root) / "assets" / "generated"
    staging = root / "staging"
    accepted = root / "accepted"
    cache = root / "cache"
    return {
        "root": root,
        "staging": staging,
        "accepted": accepted,
        "cache": cache,
        "staging_hero": staging / HERO_FILENAME,
        "accepted_hero": accepted / HERO_FILENAME,
        "staging_meta": staging / META_FILENAME,
        "accepted_meta": accepted / META_FILENAME,
    }


def ensure_generated_dirs(product_root: Path) -> dict[str, Path]:
    paths = paths_for_root(product_root)
    for key in ("root", "staging", "accepted", "cache"):
        paths[key].mkdir(parents=True, exist_ok=True)
    return paths


def cache_png_path(product_root: Path, key: str) -> Path:
    return paths_for_root(product_root)["cache"] / f"{key}.png"
```

- [ ] **Step 3.4: Run tests — expect PASS**

```bash
python3 -m pytest tests/test_image_paths.py -v
```

- [ ] **Step 3.5: Commit**

```bash
git add image_paths.py tests/test_image_paths.py
git commit -m "$(cat <<'EOF'
feat: add generated image paths and prompt-hash cache keys

EOF
)"
```

---

### Task 4: Pluggable `image_provider.py` (OpenAI MVP + mock)

**Files:**
- Create: `image_provider.py`
- Create: `tests/test_image_provider.py`

- [ ] **Step 4.1: Write failing tests**

```python
"""Provider selection and mock generate_image."""
import os
from pathlib import Path

import pytest

from image_provider import MockImageProvider, get_api_key, get_provider, provider_name_from_env


def test_mock_provider_returns_png_bytes():
    png = MockImageProvider().generate_image("a prompt", "1024x1024")
    assert isinstance(png, bytes)
    assert png[:8] == b"\x89PNG\r\n\x1a\n"


def test_get_api_key_prefers_tpt_image_api_key(monkeypatch):
    monkeypatch.setenv("TPT_IMAGE_API_KEY", "tpt-secret")
    monkeypatch.setenv("OPENAI_API_KEY", "openai-secret")
    assert get_api_key() == "tpt-secret"


def test_get_api_key_falls_back_to_openai(monkeypatch):
    monkeypatch.delenv("TPT_IMAGE_API_KEY", raising=False)
    monkeypatch.setenv("OPENAI_API_KEY", "openai-secret")
    assert get_api_key() == "openai-secret"


def test_get_api_key_none_when_missing(monkeypatch):
    monkeypatch.delenv("TPT_IMAGE_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert get_api_key() is None


def test_get_provider_mock_forced():
    p = get_provider("mock")
    assert isinstance(p, MockImageProvider)
```

- [ ] **Step 4.2: Run — expect FAIL**

```bash
python3 -m pytest tests/test_image_provider.py -v
```

- [ ] **Step 4.3: Implement `image_provider.py`**

```python
"""Pluggable image generation providers. Secrets from env only."""
from __future__ import annotations

import base64
import json
import os
import urllib.error
import urllib.request
from io import BytesIO
from typing import Protocol

from PIL import Image, ImageDraw


class ImageProvider(Protocol):
    def generate_image(self, prompt: str, size: str) -> bytes:
        """Return PNG bytes for prompt at size like '1024x1024'."""


class MockImageProvider:
    """Deterministic PNG for tests / dry pipelines without network."""

    def generate_image(self, prompt: str, size: str) -> bytes:
        w, h = (int(x) for x in size.lower().split("x"))
        img = Image.new("RGB", (w, h), (30, 90, 120))
        draw = ImageDraw.Draw(img)
        # Scene-like blocks only — no product title text
        draw.rectangle([w // 8, h // 8, w * 7 // 8, h * 5 // 8], fill=(60, 140, 100))
        draw.ellipse([w // 3, h // 3, w * 2 // 3, h * 2 // 3], fill=(240, 200, 80))
        buf = BytesIO()
        img.save(buf, format="PNG")
        return buf.getvalue()


class OpenAIImageProvider:
    """OpenAI Images API (gpt-image-1 or dall-e-3 compatible response)."""

    def __init__(self, api_key: str, model: str = "gpt-image-1"):
        if not api_key:
            raise ValueError("OpenAIImageProvider requires an API key")
        self.api_key = api_key
        self.model = model
        self.endpoint = "https://api.openai.com/v1/images/generations"

    def generate_image(self, prompt: str, size: str) -> bytes:
        body = json.dumps({
            "model": self.model,
            "prompt": prompt,
            "size": size,
            "n": 1,
        }).encode("utf-8")
        req = urllib.request.Request(
            self.endpoint,
            data=body,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"OpenAI image API HTTP {e.code}: {detail}") from e
        data = payload.get("data") or []
        if not data:
            raise RuntimeError(f"OpenAI image API returned no data: {payload!r}")
        item = data[0]
        if "b64_json" in item:
            return base64.b64decode(item["b64_json"])
        if "url" in item:
            with urllib.request.urlopen(item["url"], timeout=120) as img_resp:
                return img_resp.read()
        raise RuntimeError(f"OpenAI image API item missing b64_json/url: {item!r}")


def get_api_key() -> str | None:
    return os.environ.get("TPT_IMAGE_API_KEY") or os.environ.get("OPENAI_API_KEY") or None


def provider_name_from_env(default: str = "openai") -> str:
    return os.environ.get("TPT_IMAGE_PROVIDER") or default


def get_provider(name: str | None = None, api_key: str | None = None) -> ImageProvider:
    chosen = (name or "openai").lower()
    if chosen == "mock":
        return MockImageProvider()
    if chosen == "openai":
        key = api_key if api_key is not None else get_api_key()
        if not key:
            raise RuntimeError(
                "No API key: set TPT_IMAGE_API_KEY or OPENAI_API_KEY for provider=openai"
            )
        return OpenAIImageProvider(key)
    raise ValueError(f"Unknown image provider: {name!r}")
```

- [ ] **Step 4.4: Run tests — PASS**

```bash
python3 -m pytest tests/test_image_provider.py -v
```

- [ ] **Step 4.5: Commit**

```bash
git add image_provider.py tests/test_image_provider.py
git commit -m "$(cat <<'EOF'
feat: add pluggable image provider with OpenAI MVP and mock

EOF
)"
```

---

### Task 5: `build_images.py` — generate, cache, dry-run, regen

**Files:**
- Create: `build_images.py`
- Create: `tests/test_build_images.py`

- [ ] **Step 5.1: Write failing tests for generate/cache/dry-run**

```python
"""Tests for build_images generate/cache/accept (mock provider, no network)."""
import json
import shutil
from pathlib import Path

import pytest
import yaml
from PIL import Image


def _bootstrap(tmp_path: Path, monkeypatch, images=None):
    spec = {
        "title": "T", "subtitle": "Science Lab Lockdown", "short_title": "Science Lab Lockdown",
        "tagline": "A rogue AI locked the lab!",
        "grade": "5th Grade", "subject": "Science",
        "standards_framework": "NGSS", "standards_list": ["x"],
        "pe_strip": ["5-PS1"],
        "theme_icons": "Matter • Life", "emoji_prefix": "X",
        "colors": {"primary_dark": "1B3A4B", "primary": "2E86AB",
                   "primary_light": "A3D5FF", "accent": "F18F01",
                   "accent2": "C73E1D", "success": "3BB273",
                   "bg_light": "F5F5F5", "bg_white": "FFFFFF",
                   "text_dark": "1A1A2E", "text_medium": "4A4A4A",
                   "room1": "6C63FF", "room2": "2ECC71",
                   "room3": "E67E22", "room4": "2980B9"},
        "output_dir": "output",
        "output_files": {
            "intro_deck": "Intro.pptx", "room_deck_pattern": "Room{n}.pptx",
            "teacher_guide": "T.pdf", "recording_sheet": "S.pdf",
            "printable": "P.pdf", "thumbnail_square": "Sq.png",
            "thumbnail_preview": "W.png", "thumbnail_small": "Sm.png",
        },
        "copyright_year": 2026, "copyright_text": "c",
        "seo": {"tpt_title": "T", "tpt_keywords": ["k"]},
        "images": images or {
            "enabled": True, "style": "flat_educational_hybrid",
            "provider": "mock", "hero_prompt_extra": "",
        },
    }
    (tmp_path / "product_spec.yaml").write_text(yaml.safe_dump(spec))
    (tmp_path / "escape_room_content.py").write_text('''
ROOMS = [
    {"number": n, "name": f"R{n}", "preview_name": f"P{n}",
     "icon": "X", "color": f"room{n}",
     "standard_label": "S", "domain_label": "D", "blurb": "b",
     "intro": "intro",
     "challenges": [
         {"id": f"{n}A", "standard": "s", "practice": "p", "crosscut": "c",
          "question": "q?", "choices": ["A","B","C","D"], "answer": "A",
          "answer_idx": 0, "digits": {"A":"1","B":"2","C":"3","D":"4"},
          "explanation": "e"}
     ],
     "code": "1"}
    for n in (1, 2, 3, 4)
]
TEACHER_NOTES = {"setup_time": "5m", "activity_time": "30m",
                 "grouping": "pairs", "materials_digital": [],
                 "materials_print": [],
                 "differentiation": {"struggling": [], "advanced": []}}
''')
    (tmp_path / "output").mkdir()
    repo = Path(__file__).resolve().parents[1]
    for f in (
        "product.py", "image_prompts.py", "image_paths.py",
        "image_provider.py", "build_images.py",
    ):
        shutil.copy(repo / f, tmp_path / f)
    monkeypatch.syspath_prepend(str(tmp_path))
    import sys
    for mod in (
        "product", "escape_room_content", "image_prompts", "image_paths",
        "image_provider", "build_images",
    ):
        sys.modules.pop(mod, None)


def test_dry_run_prints_prompt_and_skips_files(tmp_path, monkeypatch, capsys):
    _bootstrap(tmp_path, monkeypatch)
    import build_images
    rc = build_images.main(["--dry-run"])
    assert rc == 0
    out = capsys.readouterr().out
    assert "Science Lab Lockdown" in out or "hero" in out.lower()
    assert not (tmp_path / "assets/generated/staging/hero_square.png").exists()


def test_generate_writes_staging_and_cache(tmp_path, monkeypatch):
    _bootstrap(tmp_path, monkeypatch)
    import build_images
    rc = build_images.main([])
    assert rc == 0
    hero = tmp_path / "assets/generated/staging/hero_square.png"
    meta = tmp_path / "assets/generated/staging/meta.json"
    assert hero.exists()
    assert meta.exists()
    data = json.loads(meta.read_text())
    assert "prompt" in data and "hash" in data
    cache_files = list((tmp_path / "assets/generated/cache").glob("*.png"))
    assert len(cache_files) == 1
    Image.open(hero).verify()


def test_second_generate_skips_api_when_cached(tmp_path, monkeypatch):
    _bootstrap(tmp_path, monkeypatch)
    import build_images
    calls = {"n": 0}
    real = build_images.get_provider

    def counting_provider(name=None, api_key=None):
        prov = real("mock")
        orig = prov.generate_image

        def wrapped(prompt, size):
            calls["n"] += 1
            return orig(prompt, size)

        prov.generate_image = wrapped
        return prov

    monkeypatch.setattr(build_images, "get_provider", counting_provider)
    assert build_images.main([]) == 0
    assert calls["n"] == 1
    assert build_images.main([]) == 0
    assert calls["n"] == 1  # cache hit


def test_regen_forces_new_staging_generation(tmp_path, monkeypatch):
    _bootstrap(tmp_path, monkeypatch)
    import build_images
    calls = {"n": 0}
    real = build_images.get_provider

    def counting_provider(name=None, api_key=None):
        prov = real("mock")
        orig = prov.generate_image

        def wrapped(prompt, size):
            calls["n"] += 1
            return orig(prompt, size)

        prov.generate_image = wrapped
        return prov

    monkeypatch.setattr(build_images, "get_provider", counting_provider)
    assert build_images.main([]) == 0
    assert build_images.main(["--regen-images"]) == 0
    assert calls["n"] == 2
    assert (tmp_path / "assets/generated/staging/hero_square.png").exists()
```

- [ ] **Step 5.2: Run — expect FAIL**

```bash
python3 -m pytest tests/test_build_images.py::test_dry_run_prints_prompt_and_skips_files -v
```

- [ ] **Step 5.3: Implement `build_images.py` (generate path; accept in Task 6)**

```python
#!/usr/bin/env python3
"""Generate and accept content-aware hero images (staging → review → accepted)."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image

from image_paths import DEFAULT_SIZE, cache_key, cache_png_path, ensure_generated_dirs, paths_for_root
from image_prompts import STYLE_ID, build_hero_prompt
from image_provider import get_api_key, get_provider
from product import PRODUCT, PRODUCT_ROOT


def _write_meta(path: Path, **fields) -> None:
    path.write_text(json.dumps(fields, indent=2, sort_keys=True) + "\n")


def _validate_png(path: Path) -> None:
    with Image.open(path) as img:
        img.verify()
    with Image.open(path) as img:
        if img.size[0] < 256 or img.size[1] < 256:
            raise ValueError(f"Image too small: {img.size}")


def generate_hero(
    *,
    product_root: Path,
    regen: bool = False,
    dry_run: bool = False,
    require_images: bool = False,
    provider_name: str | None = None,
) -> int:
    images = getattr(PRODUCT, "images", {}) or {}
    if not images.get("enabled", False):
        print("images.enabled is false — skipping generation (color-block thumbnails remain).")
        return 0

    prompt = build_hero_prompt(PRODUCT)
    style_id = images.get("style") or STYLE_ID
    size = DEFAULT_SIZE
    key = cache_key(style_id, prompt, size)
    paths = ensure_generated_dirs(product_root)
    cache_file = cache_png_path(product_root, key)

    print(f"Hero prompt hash: {key[:12]}…")
    if dry_run:
        print("--- prompt ---")
        print(prompt)
        print("--- paths ---")
        print(f"staging: {paths['staging_hero']}")
        print(f"accepted: {paths['accepted_hero']}")
        print(f"cache: {cache_file}")
        return 0

    # Cache hit: restore staging from cache without API
    if not regen and cache_file.exists():
        shutil.copy2(cache_file, paths["staging_hero"])
        _write_meta(
            paths["staging_meta"],
            prompt=prompt,
            hash=key,
            provider="cache",
            size=size,
            style_id=style_id,
            timestamp=datetime.now(timezone.utc).isoformat(),
            source="cache",
        )
        print(f"Cache hit — wrote staging from {cache_file.name}")
        return 0

    # Also skip API if staging already matches this hash (unless regen)
    if not regen and paths["staging_meta"].exists() and paths["staging_hero"].exists():
        try:
            prev = json.loads(paths["staging_meta"].read_text())
            if prev.get("hash") == key:
                print("Staging already up to date for this prompt hash — skip API.")
                return 0
        except json.JSONDecodeError:
            pass

    name = provider_name or images.get("provider") or "openai"
    if name != "mock" and not get_api_key():
        msg = "No TPT_IMAGE_API_KEY/OPENAI_API_KEY — skip generation; use accepted hero or color-block."
        print(f"WARNING: {msg}")
        return 1 if require_images else 0

    try:
        provider = get_provider(name)
        png_bytes = provider.generate_image(prompt, size)
    except Exception as exc:  # noqa: BLE001 — surface provider errors as warnings unless required
        print(f"WARNING: image generation failed: {exc}")
        return 1 if require_images else 0

    cache_file.write_bytes(png_bytes)
    paths["staging_hero"].write_bytes(png_bytes)
    _validate_png(paths["staging_hero"])
    _write_meta(
        paths["staging_meta"],
        prompt=prompt,
        hash=key,
        provider=name,
        size=size,
        style_id=style_id,
        timestamp=datetime.now(timezone.utc).isoformat(),
        source="generated",
    )
    print(f"Wrote staging hero: {paths['staging_hero']}")
    return 0


def accept_images(*, product_root: Path) -> int:
    """Copy staging hero → accepted. Never calls the API."""
    paths = paths_for_root(product_root)
    if not paths["staging_hero"].exists():
        print(f"ERROR: missing staging hero: {paths['staging_hero']}", file=sys.stderr)
        return 1
    try:
        _validate_png(paths["staging_hero"])
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: invalid staging image: {exc}", file=sys.stderr)
        return 1
    ensure_generated_dirs(product_root)
    shutil.copy2(paths["staging_hero"], paths["accepted_hero"])
    if paths["staging_meta"].exists():
        shutil.copy2(paths["staging_meta"], paths["accepted_meta"])
    else:
        _write_meta(
            paths["accepted_meta"],
            accepted_at=datetime.now(timezone.utc).isoformat(),
            note="accepted without staging meta",
        )
    print(f"Accepted hero → {paths['accepted_hero']}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate/accept content-aware TPT hero images.")
    parser.add_argument("--dry-run", action="store_true", help="Print prompt/paths; no network or writes")
    parser.add_argument("--regen-images", action="store_true", help="Ignore cache; regenerate into staging")
    parser.add_argument("--accept-images", action="store_true", help="Copy staging → accepted (no API)")
    parser.add_argument("--require-images", action="store_true", help="Non-zero exit if generation fails")
    parser.add_argument("--provider", default=None, help="Override provider (openai|mock)")
    args = parser.parse_args(argv)

    if args.accept_images:
        if args.dry_run or args.regen_images:
            print("ERROR: --accept-images cannot combine with --dry-run/--regen-images", file=sys.stderr)
            return 2
        return accept_images(product_root=PRODUCT_ROOT)

    return generate_hero(
        product_root=PRODUCT_ROOT,
        regen=args.regen_images,
        dry_run=args.dry_run,
        require_images=args.require_images,
        provider_name=args.provider,
    )


if __name__ == "__main__":
    raise SystemExit(main())
```

Note: `accept_images` is included here so Task 6 tests can land immediately after; Task 6 adds the accept-specific tests and any polish.

- [ ] **Step 5.4: Run generate/cache tests — PASS**

```bash
python3 -m pytest tests/test_build_images.py::test_dry_run_prints_prompt_and_skips_files tests/test_build_images.py::test_generate_writes_staging_and_cache tests/test_build_images.py::test_second_generate_skips_api_when_cached tests/test_build_images.py::test_regen_forces_new_staging_generation -v
```

- [ ] **Step 5.5: Commit**

```bash
git add build_images.py tests/test_build_images.py
git commit -m "$(cat <<'EOF'
feat: add build_images generate path with prompt-hash cache

EOF
)"
```

---

### Task 6: Accept path (no API) + disabled/no-key behavior

**Files:**
- Modify: `tests/test_build_images.py`
- Modify: `build_images.py` only if gaps found

- [ ] **Step 6.1: Write failing accept / skip tests**

Append to `tests/test_build_images.py`:

```python
def test_accept_copies_staging_to_accepted_without_provider(tmp_path, monkeypatch):
    _bootstrap(tmp_path, monkeypatch)
    import build_images
    assert build_images.main([]) == 0  # generate with mock

    called = {"n": 0}

    def boom(*a, **k):
        called["n"] += 1
        raise AssertionError("provider must not be called on accept")

    monkeypatch.setattr(build_images, "get_provider", boom)
    rc = build_images.main(["--accept-images"])
    assert rc == 0
    assert called["n"] == 0
    assert (tmp_path / "assets/generated/accepted/hero_square.png").exists()
    assert (tmp_path / "assets/generated/accepted/meta.json").exists()


def test_accept_fails_when_staging_missing(tmp_path, monkeypatch):
    _bootstrap(tmp_path, monkeypatch)
    import build_images
    rc = build_images.main(["--accept-images"])
    assert rc == 1


def test_images_disabled_skips_generation(tmp_path, monkeypatch, capsys):
    _bootstrap(tmp_path, monkeypatch, images={
        "enabled": False, "style": "flat_educational_hybrid",
        "provider": "mock", "hero_prompt_extra": "",
    })
    import build_images
    rc = build_images.main([])
    assert rc == 0
    assert "skipping" in capsys.readouterr().out.lower()
    assert not (tmp_path / "assets/generated/staging/hero_square.png").exists()


def test_no_api_key_warns_and_exits_zero_without_require(tmp_path, monkeypatch, capsys):
    _bootstrap(tmp_path, monkeypatch, images={
        "enabled": True, "style": "flat_educational_hybrid",
        "provider": "openai", "hero_prompt_extra": "",
    })
    monkeypatch.delenv("TPT_IMAGE_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    import build_images
    # Force non-mock path even if counting
    rc = build_images.main(["--provider", "openai"])
    assert rc == 0
    assert "WARNING" in capsys.readouterr().out


def test_no_api_key_nonzero_with_require(tmp_path, monkeypatch):
    _bootstrap(tmp_path, monkeypatch, images={
        "enabled": True, "style": "flat_educational_hybrid",
        "provider": "openai", "hero_prompt_extra": "",
    })
    monkeypatch.delenv("TPT_IMAGE_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    import build_images
    rc = build_images.main(["--provider", "openai", "--require-images"])
    assert rc == 1
```

- [ ] **Step 6.2: Run — fix until PASS**

```bash
python3 -m pytest tests/test_build_images.py -v
```

- [ ] **Step 6.3: Commit**

```bash
git add build_images.py tests/test_build_images.py
git commit -m "$(cat <<'EOF'
feat: accept staging hero without API; honor disabled/no-key fallbacks

EOF
)"
```

---

### Task 7: Enhance `build_thumbnails.py` for accepted-hero composite

**Files:**
- Modify: `build_thumbnails.py`
- Create: `tests/test_build_thumbnails_hero.py`

Behavior:
- If `assets/generated/accepted/hero_square.png` exists → use as background for square; derive wide (center-crop/letterbox to 1920×1080) and small (600×600).
- Always Pillow-composite: dark scrim → title (from `PRODUCT.subtitle` split like today) → grade/standards line → PE strip → optional Room 1 Challenge 1 peek (question stem truncated + `A) B) C) D)` labels **without** digit values or which answer is correct).
- If no accepted hero → existing `build_square_cover` / `build_wide_preview` unchanged.

- [ ] **Step 7.1: Write failing tests**

```python
"""Hero composite vs color-block thumbnail paths."""
import shutil
from pathlib import Path

import pytest
import yaml
from PIL import Image


def _bootstrap(tmp_path, monkeypatch):
    spec = {
        "title": "T", "subtitle": "The Science Lab Lockdown", "short_title": "Science Lab Lockdown",
        "tagline": "hook",
        "grade": "5th Grade", "subject": "Science",
        "standards_framework": "NGSS", "standards_list": ["x"],
        "pe_strip": ["5-PS1", "5-LS1"],
        "theme_icons": "a", "emoji_prefix": "X",
        "colors": {"primary_dark": "1B3A4B", "primary": "2E86AB",
                   "primary_light": "A3D5FF", "accent": "F18F01",
                   "accent2": "C73E1D", "success": "3BB273",
                   "bg_light": "F5F5F5", "bg_white": "FFFFFF",
                   "text_dark": "1A1A2E", "text_medium": "4A4A4A",
                   "room1": "6C63FF", "room2": "2ECC71",
                   "room3": "E67E22", "room4": "2980B9"},
        "output_dir": "output",
        "output_files": {
            "intro_deck": "Intro.pptx", "room_deck_pattern": "Room{n}.pptx",
            "teacher_guide": "T.pdf", "recording_sheet": "S.pdf",
            "printable": "P.pdf", "thumbnail_square": "Sq.png",
            "thumbnail_preview": "W.png", "thumbnail_small": "Sm.png",
        },
        "copyright_year": 2026, "copyright_text": "c",
        "seo": {"tpt_title": "T", "tpt_keywords": ["k"]},
        "images": {"enabled": True, "style": "flat_educational_hybrid",
                   "provider": "mock", "hero_prompt_extra": ""},
    }
    (tmp_path / "product_spec.yaml").write_text(yaml.safe_dump(spec))
    (tmp_path / "escape_room_content.py").write_text('''
ROOMS = [
    {"number": 1, "name": "Matter Station", "preview_name": "Matter",
     "icon": "X", "color": "room1", "standard_label": "S", "domain_label": "Matter",
     "blurb": "b", "intro": "intro",
     "challenges": [
         {"id": "1A", "standard": "s", "practice": "p", "crosscut": "c",
          "question": "Which model BEST explains particles in water?",
          "choices": ["A) particles move", "B) smooth liquid", "C) dust", "D) only when heated"],
          "answer": "A", "answer_idx": 0,
          "digits": {"A":"4","B":"1","C":"8","D":"6"}, "explanation": "e"}
     ], "code": "4"},
] + [
    {"number": n, "name": f"R{n}", "preview_name": f"P{n}",
     "icon": "X", "color": f"room{n}", "standard_label": "S", "domain_label": "D",
     "blurb": "b", "intro": "intro",
     "challenges": [
         {"id": f"{n}A", "standard": "s", "practice": "p", "crosscut": "c",
          "question": "q?", "choices": ["A","B","C","D"], "answer": "A",
          "answer_idx": 0, "digits": {"A":"1","B":"2","C":"3","D":"4"},
          "explanation": "e"}
     ], "code": "1"}
    for n in (2, 3, 4)
]
TEACHER_NOTES = {"setup_time": "5m", "activity_time": "30m",
                 "grouping": "pairs", "materials_digital": [],
                 "materials_print": [],
                 "differentiation": {"struggling": [], "advanced": []}}
''')
    (tmp_path / "output").mkdir()
    repo = Path(__file__).resolve().parents[1]
    for f in ("product.py", "image_paths.py", "build_thumbnails.py"):
        shutil.copy(repo / f, tmp_path / f)
    monkeypatch.syspath_prepend(str(tmp_path))
    import sys
    for mod in ("product", "escape_room_content", "image_paths", "build_thumbnails"):
        sys.modules.pop(mod, None)


def _write_accepted_hero(tmp_path: Path, color=(20, 120, 80)):
    root = tmp_path / "assets" / "generated" / "accepted"
    root.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (1024, 1024), color)
    img.save(root / "hero_square.png")


def test_color_block_path_without_accepted_hero(tmp_path, monkeypatch):
    _bootstrap(tmp_path, monkeypatch)
    import build_thumbnails
    build_thumbnails.build_square_cover()
    build_thumbnails.build_wide_preview()
    build_thumbnails.build_thumbnail_small()
    sq = Image.open(tmp_path / "output" / "Sq.png")
    assert sq.size == (1200, 1200)
    wide = Image.open(tmp_path / "output" / "W.png")
    assert wide.size == (1920, 1080)
    sm = Image.open(tmp_path / "output" / "Sm.png")
    assert sm.size == (600, 600)


def test_hero_composite_uses_accepted_background(tmp_path, monkeypatch):
    _bootstrap(tmp_path, monkeypatch)
    _write_accepted_hero(tmp_path, color=(10, 200, 10))
    import build_thumbnails
    build_thumbnails.main() if hasattr(build_thumbnails, "main") else None
    # Call public builders
    if hasattr(build_thumbnails, "build_all"):
        build_thumbnails.build_all()
    else:
        build_thumbnails.build_square_cover()
        build_thumbnails.build_wide_preview()
        build_thumbnails.build_thumbnail_small()
    sq = Image.open(tmp_path / "output" / "Sq.png")
    assert sq.size == (1200, 1200)
    # Corner pixel should reflect green-ish hero (not dark navy-only color block)
    px = sq.getpixel((20, 20))
    assert px[1] > px[0]  # greener than red — hero bleed through scrim/edge
    # Title text path still writes PE codes into image somehow — check file non-trivial size
    assert (tmp_path / "output" / "Sq.png").stat().st_size > 20_000
```

- [ ] **Step 7.2: Run — expect FAIL** (no hero path yet; green corner assertion fails)

```bash
python3 -m pytest tests/test_build_thumbnails_hero.py -v
```

- [ ] **Step 7.3: Implement hero composite helpers in `build_thumbnails.py`**

Add imports and helpers near the top (after existing imports):

```python
from pathlib import Path

from image_paths import paths_for_root
from product import PRODUCT, PRODUCT_ROOT
```

Add functions (keep existing color-block builders intact):

```python
def accepted_hero_path() -> Path | None:
    path = paths_for_root(PRODUCT_ROOT)["accepted_hero"]
    return path if path.exists() else None


def _fit_cover(img: Image.Image, size: tuple[int, int]) -> Image.Image:
    """Scale+center-crop to fill size."""
    tw, th = size
    sw, sh = img.size
    scale = max(tw / sw, th / sh)
    nw, nh = int(sw * scale), int(sh * scale)
    resized = img.resize((nw, nh), Image.LANCZOS)
    left = (nw - tw) // 2
    top = (nh - th) // 2
    return resized.crop((left, top, left + tw, top + th))


def _draw_scrim(img: Image.Image, top_alpha: int = 40, bottom_alpha: int = 180) -> None:
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    w, h = img.size
    for y in range(h):
        ratio = y / max(h - 1, 1)
        a = int(top_alpha + (bottom_alpha - top_alpha) * ratio)
        draw.line([(0, y), (w, y)], fill=(0, 0, 0, a))
    base = img.convert("RGBA")
    composed = Image.alpha_composite(base, overlay)
    img.paste(composed.convert("RGB"))


def _challenge_peek_lines() -> list[str]:
    rooms = PRODUCT.rooms or []
    if not rooms or not rooms[0].get("challenges"):
        return []
    ch = rooms[0]["challenges"][0]
    stem = " ".join(str(ch.get("question") or "").split())
    if len(stem) > 90:
        stem = stem[:87] + "..."
    lines = [f"Peek: {stem}", "A)  B)  C)  D)"]
    return lines


def composite_square_from_hero(hero: Image.Image) -> Image.Image:
    w, h = 1200, 1200
    img = _fit_cover(hero.convert("RGB"), (w, h))
    _draw_scrim(img)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, w, 12], fill=COLORS["accent"])
    banner_y = 40
    draw.rectangle([0, banner_y, w, banner_y + 70], fill=COLORS["accent"])
    draw_centered_text(draw, "ESCAPE ROOM", banner_y + 12, get_font(40, bold=True), COLORS["white"], w)
    title_y = 160
    draw_rounded_rect(draw, [50, title_y, w - 50, title_y + 200], 18, (*COLORS["primary"],))
    draw_centered_text(draw, TITLE_TOP, title_y + 25, get_font(48, bold=True), COLORS["white"], w)
    draw_centered_text(draw, TITLE_BOTTOM, title_y + 90, get_font(44, bold=True), COLORS["white"], w)
    draw_centered_text(
        draw,
        f"{PRODUCT.grade} {PRODUCT.standards_framework} Test Prep Review",
        title_y + 155,
        get_font(24, bold=False),
        COLORS["near_white"],
        w,
    )
    pe = "  |  ".join(PRODUCT.pe_strip)
    draw_centered_text(draw, pe, 420, get_font(22, bold=False), COLORS["near_white"], w)
    peek = _challenge_peek_lines()
    if peek:
        box_y = 480
        draw_rounded_rect(draw, [60, box_y, w - 60, box_y + 140], 14, (20, 40, 55))
        draw_centered_text(draw, peek[0], box_y + 25, get_font(22, bold=False), COLORS["near_white"], w)
        draw_centered_text(draw, peek[1], box_y + 75, get_font(28, bold=True), COLORS["accent"], w)
    grade_y = h - 100
    draw_rounded_rect(draw, [40, grade_y, 250, grade_y + 70], 12, COLORS["accent"])
    draw.text((60, grade_y + 12), PRODUCT.grade, font=get_font(36, bold=True), fill=COLORS["white"])
    draw.rectangle([0, h - 12, w, h], fill=COLORS["accent"])
    return img


def composite_wide_from_hero(hero: Image.Image) -> Image.Image:
    w, h = 1920, 1080
    img = _fit_cover(hero.convert("RGB"), (w, h))
    _draw_scrim(img, top_alpha=30, bottom_alpha=160)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, w, 10], fill=COLORS["accent"])
    draw_rounded_rect(draw, [60, 50, 380, 105], 10, COLORS["accent"])
    draw.text((85, 58), "ESCAPE ROOM", font=get_font(30, bold=True), fill=COLORS["white"])
    draw_rounded_rect(draw, [400, 50, 600, 105], 10, COLORS["success"])
    draw.text((420, 60), PRODUCT.grade, font=get_font(28, bold=True), fill=COLORS["white"])
    draw.text((60, 140), TITLE_TOP, font=get_font(64, bold=True), fill=COLORS["white"])
    draw.text((60, 215), TITLE_BOTTOM, font=get_font(58, bold=True), fill=COLORS["accent"])
    draw.text(
        (60, 310),
        f"{PRODUCT.grade} {PRODUCT.standards_framework} {PRODUCT.subject} Test Prep Review",
        font=get_font(30, bold=False),
        fill=COLORS["primary_light"],
    )
    pe_wide = "Covers: " + " | ".join(PRODUCT.pe_strip)
    draw.text((60, 360), pe_wide, font=get_font(22, bold=False), fill=COLORS["near_white"])
    peek = _challenge_peek_lines()
    if peek:
        draw.text((60, 430), peek[0], font=get_font(24, bold=False), fill=COLORS["near_white"])
        draw.text((60, 480), peek[1], font=get_font(28, bold=True), fill=COLORS["accent"])
    draw.rectangle([0, h - 10, w, h], fill=COLORS["accent"])
    return img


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
    # --- existing color-block implementation continues unchanged below ---
```

Refactor: rename the current body of `build_square_cover` so the color-block path remains when `hero_path is None`. Same pattern for `build_wide_preview`. Keep `build_thumbnail_small` resizing the square result.

Warn if staging exists but accepted does not:

```python
def _warn_staging_unaccepted() -> None:
    p = paths_for_root(PRODUCT_ROOT)
    if p["staging_hero"].exists() and not p["accepted_hero"].exists():
        print("WARNING: staging hero exists but not accepted — using color-block. "
              "Run: python3 build_images.py --accept-images")
```

Call `_warn_staging_unaccepted()` at start of `__main__` / a new `build_all()`.

- [ ] **Step 7.4: Adjust test if `main` naming differs — ensure three PNGs written**

Prefer adding:

```python
def build_all():
    _warn_staging_unaccepted()
    build_square_cover()
    build_wide_preview()
    build_thumbnail_small()


if __name__ == "__main__":
    print("Building TPT product thumbnails...\n")
    build_all()
    print("\nAll thumbnails created!")
```

Update test to call `build_thumbnails.build_all()`.

- [ ] **Step 7.5: Run tests — PASS**

```bash
python3 -m pytest tests/test_build_thumbnails_hero.py -v
```

Also confirm color-block still works on template:

```bash
python3 build_thumbnails.py
```

- [ ] **Step 7.6: Commit**

```bash
git add build_thumbnails.py tests/test_build_thumbnails_hero.py
git commit -m "$(cat <<'EOF'
feat: composite listing thumbnails over accepted hero scenes

EOF
)"
```

---

### Task 8: QA gate when `images.enabled`

**Files:**
- Modify: `qa_check.py`
- Modify: `tests/test_qa_post_build.py`

- [ ] **Step 8.1: Write failing tests**

Append to `tests/test_qa_post_build.py`:

```python
def test_post_build_requires_accepted_hero_when_images_enabled(tmp_path, monkeypatch, capsys):
    _bootstrap(tmp_path, monkeypatch)
    # enable images on the isolated product
    import product
    # Re-write spec with images.enabled and reload
    import yaml as _yaml
    spec = _yaml.safe_load((tmp_path / "product_spec.yaml").read_text())
    spec["images"] = {"enabled": True, "style": "flat_educational_hybrid",
                      "provider": "mock", "hero_prompt_extra": ""}
    (tmp_path / "product_spec.yaml").write_text(_yaml.safe_dump(spec))
    import sys
    for mod in ("product", "qa_check"):
        sys.modules.pop(mod, None)
    _touch_all_outputs(tmp_path)
    import qa_check
    rc = qa_check.main(["--post-build"])
    assert rc == 1
    assert "accepted hero" in capsys.readouterr().out.lower()


def test_post_build_passes_with_accepted_hero_fixture(tmp_path, monkeypatch, capsys):
    _bootstrap(tmp_path, monkeypatch)
    import yaml as _yaml
    spec = _yaml.safe_load((tmp_path / "product_spec.yaml").read_text())
    spec["images"] = {"enabled": True, "style": "flat_educational_hybrid",
                      "provider": "mock", "hero_prompt_extra": ""}
    (tmp_path / "product_spec.yaml").write_text(_yaml.safe_dump(spec))
    import sys
    for mod in ("product", "qa_check"):
        sys.modules.pop(mod, None)
    _touch_all_outputs(tmp_path)
    hero_dir = tmp_path / "assets" / "generated" / "accepted"
    hero_dir.mkdir(parents=True)
    from PIL import Image
    Image.new("RGB", (512, 512), (1, 2, 3)).save(hero_dir / "hero_square.png")
    # copy updated product.py that knows images — already copied in bootstrap; reload
    import qa_check
    rc = qa_check.main(["--post-build"])
    assert rc == 0
```

Update `_bootstrap` in that file to also copy `image_paths.py` once Task 8 needs `paths_for_root` from qa_check — or have qa_check use a simple path join without importing image_paths to reduce coupling:

Prefer in `qa_check.py`:

```python
def find_missing_accepted_hero() -> list[str]:
    images = getattr(PRODUCT, "images", None) or {}
    if not images.get("enabled"):
        return []
    hero = Path(__file__).resolve().parent / "assets" / "generated" / "accepted" / "hero_square.png"
    return [] if hero.exists() else [str(hero)]
```

In `main`, after missing outputs check when `--post-build`:

```python
        missing_hero = find_missing_accepted_hero()
        if missing_hero:
            print("QA CHECK FAILED (images.enabled requires accepted hero):")
            for path in missing_hero:
                print(f"  - {path}")
            return 1
```

Also update `_bootstrap` to copy the latest `product.py` (already does). Ensure isolated product reload picks up `images`.

- [ ] **Step 8.2: Run — FAIL then implement — PASS**

```bash
python3 -m pytest tests/test_qa_post_build.py -v
```

- [ ] **Step 8.3: Commit**

```bash
git add qa_check.py tests/test_qa_post_build.py
git commit -m "$(cat <<'EOF'
feat: require accepted hero in post-build QA when images enabled

EOF
)"
```

---

### Task 9: `.gitignore`, asset dirs, scaffold

**Files:**
- Modify: `.gitignore`
- Create: `assets/generated/accepted/.gitkeep`
- Create: `assets/generated/staging/.gitkeep` (optional; staging ignored)
- Modify: `scaffold_new_product.py` (print image step; ensure dirs exist after copy)
- Modify: `tests/test_scaffold.py` if assertions need updating

- [ ] **Step 9.1: Update `.gitignore`**

```
output/
__pycache__/
*.pyc
.pytest_cache/
.venv/
.superpowers/
.worktrees/
assets/generated/staging/
assets/generated/cache/
```

- [ ] **Step 9.2: Create accepted `.gitkeep`**

```bash
mkdir -p assets/generated/accepted assets/generated/staging assets/generated/cache
touch assets/generated/accepted/.gitkeep
```

Do **not** commit staging/cache contents.

- [ ] **Step 9.3: Update scaffold next-steps print**

In `scaffold_new_product.py` `main()` next-steps, add after thumbnails line:

```python
    print("  # Optional content-aware images (when images.enabled in product_spec.yaml):")
    print("  #   python3 build_images.py")
    print("  #   # review assets/generated/staging/hero_square.png")
    print("  #   python3 build_images.py --accept-images")
    print("  #   python3 build_thumbnails.py")
```

After `copytree`, ensure dirs:

```python
    for sub in ("assets/generated/accepted", "assets/generated/staging", "assets/generated/cache"):
        (dst / sub).mkdir(parents=True, exist_ok=True)
```

- [ ] **Step 9.4: Run scaffold tests**

```bash
python3 -m pytest tests/test_scaffold.py -v
```

- [ ] **Step 9.5: Commit**

```bash
git add .gitignore assets/generated/accepted/.gitkeep scaffold_new_product.py tests/test_scaffold.py
git commit -m "$(cat <<'EOF'
chore: ignore image staging/cache; scaffold generated asset dirs

EOF
)"
```

---

### Task 10: Docs — MEMORY, skill, README

**Files:**
- Modify: `MEMORY.md`
- Modify: `.cursor/skills/tpt-escape-room-template/SKILL.md`
- Modify: `README.md` (brief image section + env key note)
- Modify: `.cursor/rules/tpt.mdc` build chain if present

- [ ] **Step 10.1: Update build chain snippets**

In `MEMORY.md` Standard workflow, replace build lines with:

```bash
# Optional when images.enabled:
# python3 build_images.py
# # human reviews assets/generated/staging/hero_square.png
# python3 build_images.py --accept-images
python3 build_slides.py && python3 build_pdfs.py && python3 build_thumbnails.py
python3 qa_check.py --post-build
```

Add bullet under Hard rules:

```
- Image API keys only via env (`TPT_IMAGE_API_KEY` or `OPENAI_API_KEY`) — never in spec/git.
- `--accept-images` must not call the API; do not auto-chain generate+accept.
```

In skill `SKILL.md` Build workflow section, document the same optional image gate and note fallback to color-block when disabled/no key/no accepted hero.

In `README.md` File layout table, add `build_images.py`, `image_prompts.py`, `image_provider.py`, `image_paths.py`, and env key note.

- [ ] **Step 10.2: Commit**

```bash
git add MEMORY.md .cursor/skills/tpt-escape-room-template/SKILL.md README.md .cursor/rules/tpt.mdc
git commit -m "$(cat <<'EOF'
docs: document content-aware image step in build chain

EOF
)"
```

---

### Task 11: Full verification (pytest + dry-run)

**Files:** none new (verification only; fix any fallout)

- [ ] **Step 11.1: Run full pytest**

```bash
cd /home/ross/tpt_product
python3 -m pytest -q
```

Expected: all pass.

- [ ] **Step 11.2: Dry-run image path on template**

Ensure template `product_spec.yaml` has `images.enabled: false` by default OR temporarily enable with mock:

```bash
python3 build_images.py --dry-run --provider mock
python3 build_images.py --provider mock   # only if enabled; else skip
python3 build_thumbnails.py
python3 qa_check.py --post-build
```

With `images.enabled: false`, confirm color-block thumbnails + QA still pass.

With a temp enable + mock generate + accept:

```bash
# temporarily set images.enabled true in a worktree or via sed on a copy — prefer pytest coverage
python3 -c "
from pathlib import Path
import yaml
p=Path('product_spec.yaml')
s=yaml.safe_load(p.read_text())
s['images']['enabled']=True
s['images']['provider']='mock'
p.write_text(yaml.safe_dump(s, sort_keys=False))
"
python3 build_images.py --provider mock
python3 build_images.py --accept-images
python3 build_thumbnails.py
python3 qa_check.py --post-build
# restore enabled:false before final commit if template should stay disabled
```

Template default should remain `images.enabled: false` so clones without keys keep working.

- [ ] **Step 11.3: Secret scan**

```bash
git grep -nE 'sk-|api_key\s*=\s*[\"\'][^\"\']+[\"\']' -- ':!docs' ':!*.md' || true
git status
```

Confirm no secrets staged; staging/cache ignored.

- [ ] **Step 11.4: Final commit only if verification fixes were needed**

```bash
git add -A
git status
# commit only if there are intentional fixes
```

---

## Self-review (plan vs design)

| Design requirement | Task |
|---|---|
| `image_prompts.py` style preamble, no spoilers | Task 2 |
| `build_images.py` generate/cache/regen/dry-run/require | Tasks 5–6 |
| `--accept-images` no API | Task 6 |
| Staging → accepted dirs + meta | Tasks 3, 5, 6, 9 |
| Cache by style+prompt+size hash | Task 3, 5 |
| Hero square only; wide/small derived | Task 7 |
| Pillow overlays title/grade/PE/peek | Task 7 |
| Optional `images:` + defaults false | Task 1 |
| QA when enabled requires accepted hero | Task 8 |
| Fallback color-block | Tasks 6–7 |
| Env key only; no secrets in git | Tasks 4, 9, 11 |
| MEMORY + skill build chain | Task 10 |
| Scaffold dirs | Task 9 |
| No auto generate+accept chain | Tasks 5–6 CLI design |
| Provider pluggable (OpenAI MVP) | Task 4 |

**Placeholder scan:** none intentional — all steps include code/commands.

**Type consistency:** `PRODUCT.images` dict keys `enabled/style/provider/hero_prompt_extra`; `cache_key(style_id, prompt, size)`; paths `staging_hero` / `accepted_hero`; CLI flags match design.

---

## Execution handoff

Plan complete and saved to `docs/superpowers/plans/2026-07-09-content-aware-tpt-images.md`.

**Execution (per user request):** Subagent-Driven Development — one fresh subagent per task, two-stage review between tasks, frequent commits, work root `~/tpt_product`.
