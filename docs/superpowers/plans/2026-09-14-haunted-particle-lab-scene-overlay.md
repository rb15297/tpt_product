# Haunted Particle Lab Scene Overlay Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Opt-in full-bleed scene overlay for Google Site challenge pages (template first, then product 38), with 12 accepted 1280×720 RGB stills, print twins of those stills, QA only when the flag is on, and a student-site deploy to `rb15297/haunted-particle-lab`.

**Architecture:** `product_spec.yaml` gains `challenge_layout: card | scene_overlay` (default `card`). Template builders emit overlay HTML/CSS and copy `accepted/scenes/{id}.png` only when the flag is `scene_overlay`. Product 38 ports those diffs into its existing `single_lab` builders (do **not** overwrite `build_sites.py` with a raw template copy), sets the flag on, disables clips, and generates new scene stills. Challenge clips stay unused on disk.

**Tech Stack:** Python 3, PyYAML, Pillow, pytest, fpdf2, Cursor GenerateImage, GitHub Pages (`rb15297/haunted-particle-lab`).

## Global Constraints

- Spec of record: `~/tpt_product38/docs/superpowers/specs/2026-09-14-haunted-particle-lab-scene-overlay-design.md`. If anything conflicts with the old three-shrink clip player, follow this overlay spec.
- Template first at `~/tpt_product`. Do not rebuild or deploy any product other than 38.
- Product 38 is not a git repo. Writes under `~/tpt_product38` need unrestricted permissions when the workspace is `tpt_product2`.
- `challenge_layout` allowed values: `card` (default), `scene_overlay`. Omit/blank = `card`.
- When `card`, challenge HTML matches today’s template (centered card). Overlay CSS and scene-still QA run **only** when the flag is `scene_overlay`.
- Overlay pages never emit challenge `<video>`. Template may still support clips on `card` products; product 38 sets `clips.enabled: false`.
- Overlay must work with the template’s default `site_hub: rooms`. Product 38 keeps `site_hub: single_lab` (Lock n of 3).
- Asset path: `assets/generated/accepted/scenes/{id}.png` → site `output/{site_dir}/assets/scenes/{id}.png`. Same still for print.
- Scene still: real PNG, 1280×720 RGB. Reject JPEG bytes named `.png`. Convert Grok output with Pillow.
- 12 challenges, IDs `1A`–`3D`, master code `7864-8965-7489`.
- `pe_strip` stays a YAML list: `["5-PS1", "5-PS1-1"]`. Price `$7.99`.
- Never hardcode title / grade / colors / filenames in `build_*.py`.
- Do not ship teacher PDFs to Pages. Use `python3`.
- Do not invent celebration/final MP4s. After live Pages, ask and wait.
- Do not delete old `accepted/clips/` or `clip_prompts.py`. Leave unused. Do not run `stitch_challenge_clips.py` for 38.
- Do not copy stems from `~/tpt_product4` or Tiny World Trek. No 5-PS1-2/3/4 items.
- No git commits unless the human asks. Template commit must not push other product remotes.

---

## File map

### Template `~/tpt_product`

| File | Role |
|---|---|
| `product.py` | Validate/expose `PRODUCT.challenge_layout` |
| `image_paths.py` | `accepted_scenes_dir`, `accepted_scene_still`, `is_valid_scene_png`, `normalize_scene_png` |
| `build_sites.py` | Overlay CSS/HTML, copy scene stills, no overlay CSS when card |
| `build_pdfs.py` | Embed scene still when overlay |
| `qa_check.py` | Require valid scene PNG per challenge id only when overlay |
| `tests/test_product.py` | Enum + default |
| `tests/test_image_paths.py` | New: scene path + PNG checks |
| `tests/test_build_sites.py` | Flag off identical card; flag on overlay markup |
| `tests/test_qa_post_build.py` | Scene stills required only when overlay |

### Product `~/tpt_product38`

| File | Role |
|---|---|
| `product.py`, `image_paths.py`, `build_sites.py`, `build_pdfs.py`, `qa_check.py` | Port overlay/flag/scene-path diffs; keep `single_lab` + Halloween strings |
| `product_spec.yaml` | `challenge_layout: scene_overlay`, `clips.enabled: false` |
| `scene_prompts.py` | **Create** — one prompt per challenge id |
| `clip_prompts.py` | Leave unused |
| `escape_room_content.py` | Swap clip-player chrome language; keep IDs/codes/science |
| `build_listing.py` | No twelve videos / no “still from each clip” |
| `tests/*` | Overlay, listing, three-shrink flag, scene prompts |
| `assets/generated/accepted/scenes/{1A…3D}.png` | 12 real RGB PNGs |

---

### Task 1: Template `challenge_layout` on Product

**Files:**
- Modify: `~/tpt_product/product.py`
- Test: `~/tpt_product/tests/test_product.py`

**Interfaces:**
- Consumes: optional `challenge_layout` key in `product_spec.yaml`
- Produces: `PRODUCT.challenge_layout: str` (`"card"` or `"scene_overlay"`)

- [ ] **Step 1: Write the failing tests**

Add to `tests/test_product.py`:

```python
def test_product_challenge_layout_defaults_to_card(isolated_product):
    import product
    assert product.PRODUCT.challenge_layout == "card"


def test_product_loads_scene_overlay_layout(tmp_path, monkeypatch):
    _write_spec(tmp_path, overrides={"challenge_layout": "scene_overlay"})
    _write_content(tmp_path)
    real_product = Path(__file__).resolve().parents[1] / "product.py"
    shutil.copy(real_product, tmp_path / "product.py")
    monkeypatch.syspath_prepend(str(tmp_path))
    import sys
    for mod in ("product", "escape_room_content"):
        sys.modules.pop(mod, None)
    import product
    assert product.PRODUCT.challenge_layout == "scene_overlay"


def test_product_rejects_unknown_challenge_layout(tmp_path, monkeypatch):
    _write_spec(tmp_path, overrides={"challenge_layout": "split"})
    _write_content(tmp_path)
    real_product = Path(__file__).resolve().parents[1] / "product.py"
    shutil.copy(real_product, tmp_path / "product.py")
    monkeypatch.syspath_prepend(str(tmp_path))
    import sys
    for mod in ("product", "escape_room_content"):
        sys.modules.pop(mod, None)
    with pytest.raises(ValueError, match="challenge_layout"):
        import product  # noqa: F401
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `cd ~/tpt_product && python3 -m pytest tests/test_product.py -k challenge_layout -v`

Expected: FAIL (`challenge_layout` not defined)

- [ ] **Step 3: Implement loader**

In `product.py`, after `_DEFAULT_IMAGES`:

```python
_ALLOWED_CHALLENGE_LAYOUTS = frozenset({"card", "scene_overlay"})


def _load_challenge_layout(spec: dict) -> str:
    raw = spec.get("challenge_layout")
    if raw in (None, ""):
        return "card"
    layout = str(raw)
    if layout not in _ALLOWED_CHALLENGE_LAYOUTS:
        raise ValueError(
            f"product_spec.yaml challenge_layout must be one of "
            f"{sorted(_ALLOWED_CHALLENGE_LAYOUTS)}, got {layout!r}"
        )
    return layout
```

On `Product`: `challenge_layout: str = "card"`

In `_load()`: `challenge_layout=_load_challenge_layout(spec),`

Do **not** add `challenge_layout` as a required top-level spec key.

- [ ] **Step 4: Run tests to verify they pass**

Run: `cd ~/tpt_product && python3 -m pytest tests/test_product.py -k challenge_layout -v`

Expected: PASS

---

### Task 2: Template scene image paths + PNG helpers

**Files:**
- Modify: `~/tpt_product/image_paths.py`
- Create: `~/tpt_product/tests/test_image_paths.py`

**Interfaces:**
- Consumes: `paths_for_root(product_root)["accepted"]`
- Produces:
  - `SCENE_SIZE = (1280, 720)`
  - `accepted_scenes_dir(product_root: Path) -> Path`
  - `accepted_scene_still(product_root: Path, challenge_id: str) -> Path`
  - `is_valid_scene_png(path: Path) -> bool`
  - `normalize_scene_png(src: Path, dest: Path) -> None`

- [ ] **Step 1: Write the failing tests**

```python
from pathlib import Path
from io import BytesIO

from PIL import Image

from image_paths import (
    SCENE_SIZE,
    accepted_scene_still,
    accepted_scenes_dir,
    is_valid_scene_png,
    normalize_scene_png,
    paths_for_root,
)


def test_scene_paths_live_under_accepted_scenes(tmp_path: Path):
    scenes = accepted_scenes_dir(tmp_path)
    assert scenes == paths_for_root(tmp_path)["accepted"] / "scenes"
    assert accepted_scene_still(tmp_path, "1A") == scenes / "1A.png"
    assert accepted_scene_still(tmp_path, "3D") == scenes / "3D.png"


def test_is_valid_scene_png_rejects_jpeg_bytes_named_png(tmp_path: Path):
    path = tmp_path / "fake.png"
    Image.new("RGB", SCENE_SIZE, (10, 20, 30)).save(path, format="JPEG")
    assert path.suffix == ".png"
    assert is_valid_scene_png(path) is False


def test_normalize_scene_png_writes_real_1280x720_rgb(tmp_path: Path):
    src = tmp_path / "grok.jpg"
    dest = tmp_path / "out.png"
    Image.new("RGB", (640, 360), (40, 50, 60)).save(src, format="JPEG")
    normalize_scene_png(src, dest)
    assert is_valid_scene_png(dest) is True
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `cd ~/tpt_product && python3 -m pytest tests/test_image_paths.py -v`

Expected: FAIL (import error)

- [ ] **Step 3: Implement helpers**

Append to `image_paths.py`:

```python
from PIL import Image

SCENE_SIZE = (1280, 720)


def accepted_scenes_dir(product_root: Path) -> Path:
    return paths_for_root(product_root)["accepted"] / "scenes"


def accepted_scene_still(product_root: Path, challenge_id: str) -> Path:
    return accepted_scenes_dir(product_root) / f"{challenge_id}.png"


def is_valid_scene_png(path: Path) -> bool:
    if not path.is_file():
        return False
    try:
        with Image.open(path) as im:
            im.load()
            return (
                im.format == "PNG"
                and im.mode == "RGB"
                and im.size == SCENE_SIZE
            )
    except Exception:
        return False


def normalize_scene_png(src: Path, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        rgb = im.convert("RGB")
        if rgb.size != SCENE_SIZE:
            rgb = rgb.resize(SCENE_SIZE, Image.Resampling.LANCZOS)
        rgb.save(dest, format="PNG")
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cd ~/tpt_product && python3 -m pytest tests/test_image_paths.py -v`

Expected: PASS

---

### Task 3: Template overlay HTML/CSS (opt-in)

**Files:**
- Modify: `~/tpt_product/build_sites.py`
- Test: `~/tpt_product/tests/test_build_sites.py`

**Interfaces:**
- Consumes: `PRODUCT.challenge_layout`, `accepted_scene_still(PRODUCT_ROOT, id)`
- Produces: when overlay — `body.scene-overlay`, `.scene-bg` with `background-image` to `../assets/scenes/{id}.png`, `.scene-pane` containing progress + stem + A–D + Back/Next; copied stills under `assets/scenes/`. When card — identical current card markup, no overlay class, no overlay CSS, no `assets/scenes/` requirement.

- [ ] **Step 1: Write the failing tests**

In `tests/test_build_sites.py`, keep `test_build_sites_smoke` and add assertions that the default (no flag) challenge page has `class="card"`, no `scene-overlay`, no `scene-bg`, and CSS has no `.scene-pane`.

Add:

```python
def _set_challenge_layout(tmp_path: Path, layout: str) -> None:
    spec_path = tmp_path / "product_spec.yaml"
    spec = yaml.safe_load(spec_path.read_text())
    spec["challenge_layout"] = layout
    spec_path.write_text(yaml.safe_dump(spec))
    _reload_site_modules()


def test_card_layout_omits_overlay_class_and_scene_assets(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    import build_sites
    import product
    assert build_sites.main() == 0
    root = product.PRODUCT.site_root()
    html = (root / "room1" / "challenge-1A.html").read_text()
    css = (root / "assets" / "styles.css").read_text()
    assert 'class="card"' in html
    assert "scene-overlay" not in html
    assert "scene-bg" not in html
    assert ".scene-pane" not in css
    assert not (root / "assets" / "scenes").exists()


def test_scene_overlay_emits_background_and_pane(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    _set_challenge_layout(tmp_path, "scene_overlay")
    from image_paths import accepted_scene_still
    dest = accepted_scene_still(tmp_path, "1A")
    dest.parent.mkdir(parents=True, exist_ok=True)
    from PIL import Image
    Image.new("RGB", (1280, 720), (20, 30, 40)).save(dest, format="PNG")
    import build_sites
    assert build_sites.main() == 0
    html = (tmp_path / "output" / "escape_room_site" / "room1" / "challenge-1A.html").read_text()
    css = (tmp_path / "output" / "escape_room_site" / "assets" / "styles.css").read_text()
    assert "scene-overlay" in html
    assert "scene-bg" in html
    assert "assets/scenes/1A.png" in html
    assert "background-image" in html
    assert "scene-pane" in html
    assert "<video" not in html
    assert ".scene-pane" in css
    copied = tmp_path / "output" / "escape_room_site" / "assets" / "scenes" / "1A.png"
    assert copied.is_file()
    # landing / intro / unlock stay card chrome
    index = (tmp_path / "output" / "escape_room_site" / "index.html").read_text()
    assert "scene-overlay" not in index
    intro = (tmp_path / "output" / "escape_room_site" / "room1" / "index.html").read_text()
    assert "scene-overlay" not in intro
    unlock = (tmp_path / "output" / "escape_room_site" / "room1" / "unlock.html").read_text()
    assert "scene-overlay" not in unlock
```

Copy `image_paths.py` in `_site_product` if not already (template already imports it from repo via sys.path; still copy it so overlay helpers resolve in the isolated folder).

- [ ] **Step 2: Run tests to verify they fail**

Run: `cd ~/tpt_product && python3 -m pytest tests/test_build_sites.py -v`

Expected: FAIL on overlay assertions

- [ ] **Step 3: Implement overlay in `build_sites.py`**

Imports: add `accepted_scene_still`.

```python
def _is_scene_overlay() -> bool:
    return getattr(PRODUCT, "challenge_layout", "card") == "scene_overlay"
```

`_layout` gains `body_class: str = ""`:

```python
def _layout(title: str, body: str, *, root_prefix: str = ".", body_class: str = "") -> str:
    cls = f' class="{_esc(body_class)}"' if body_class else ""
    return f"""<!DOCTYPE html>
...
<body{cls}>
{body}
...
```

Append overlay CSS **only** when `_is_scene_overlay()`:

```css
body.scene-overlay {
  background: #111;
  min-height: 100vh;
}
body.scene-overlay .scene-bg {
  position: fixed;
  inset: 0;
  background-size: cover;
  background-position: left center;
  background-repeat: no-repeat;
  z-index: 0;
}
body.scene-overlay .scene-pane {
  position: relative;
  z-index: 1;
  margin: 1.25rem 1.5rem 1.25rem auto;
  width: min(26rem, 34vw);
  max-height: calc(100vh - 2.5rem);
  overflow: auto;
  background: rgba(255, 255, 255, 0.82);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-radius: 1rem;
  padding: 1.1rem 1.15rem 1.2rem;
  box-shadow: 0 12px 36px rgba(26, 26, 46, 0.28);
}
body.scene-overlay .scene-pane .room-banner { margin-bottom: 0.75rem; }
body.scene-overlay .scene-pane .nav { margin-top: 1rem; }
@media (max-width: 899px) {
  body.scene-overlay .scene-bg { background-position: center top; }
  body.scene-overlay .scene-pane {
    width: auto;
    margin: 42vh 1rem 1.25rem;
    max-height: none;
  }
}
```

Challenge loop: if overlay, write:

```html
<div class="scene-bg" style="background-image:url('../assets/scenes/{id}.png')"></div>
<aside class="scene-pane">
  {_progress_html(...)}
  <p class="meta">...</p>
  <h2>Challenge {i+1} of {len}</h2>
  <p>question</p>
  <div class="choices" data-choices data-room="{n}" data-challenge-id="...">...</div>
  {_nav(...)}
</aside>
```

with `_layout(..., body_class="scene-overlay")`. Else keep the existing `.wrap` + `.card` block **byte-identical**.

`write_assets`: if overlay, copy each existing `accepted_scene_still` to `assets/scenes/{id}.png`. Missing stills: still emit HTML; do not fail the builder.

Do not emit challenge `<video>` on overlay pages.

- [ ] **Step 4: Run tests to verify they pass**

Run: `cd ~/tpt_product && python3 -m pytest tests/test_build_sites.py -v`

Expected: PASS

---

### Task 4: Template print hook + overlay QA

**Files:**
- Modify: `~/tpt_product/build_pdfs.py` (printable challenge loop after the question, before choices)
- Modify: `~/tpt_product/qa_check.py`
- Test: `~/tpt_product/tests/test_qa_post_build.py`

**Interfaces:**
- Consumes: `PRODUCT.challenge_layout`, `accepted_scene_still`, `is_valid_scene_png`
- Produces: `find_missing_scene_stills() -> list[str]` — empty when layout is `card`; otherwise a path per missing/invalid still. Printable embeds the same still when the file exists.

- [ ] **Step 1: Write the failing QA tests**

Copy `image_paths.py` in `_bootstrap`. Add:

```python
def test_card_layout_does_not_require_scene_stills(tmp_path, monkeypatch):
    _bootstrap(tmp_path, monkeypatch)
    _touch_all_outputs(tmp_path)
    import qa_check
    assert qa_check.find_missing_scene_stills() == []
    assert qa_check.main(["--post-build"]) == 0


def test_overlay_post_build_fails_without_scene_stills(tmp_path, monkeypatch):
    _bootstrap(tmp_path, monkeypatch)
    spec = yaml.safe_load((tmp_path / "product_spec.yaml").read_text())
    spec["challenge_layout"] = "scene_overlay"
    (tmp_path / "product_spec.yaml").write_text(yaml.safe_dump(spec))
    import sys
    for mod in ("product", "qa_check"):
        sys.modules.pop(mod, None)
    _touch_all_outputs(tmp_path)
    import qa_check
    assert qa_check.main(["--post-build"]) == 1


def test_overlay_post_build_passes_with_valid_scene_pngs(tmp_path, monkeypatch):
    from PIL import Image
    from image_paths import SCENE_SIZE, accepted_scene_still
    _bootstrap(tmp_path, monkeypatch)
    spec = yaml.safe_load((tmp_path / "product_spec.yaml").read_text())
    spec["challenge_layout"] = "scene_overlay"
    (tmp_path / "product_spec.yaml").write_text(yaml.safe_dump(spec))
    import sys
    for mod in ("product", "qa_check"):
        sys.modules.pop(mod, None)
    _touch_all_outputs(tmp_path)
    import product
    for room in product.PRODUCT.rooms:
        for ch in room["challenges"]:
            path = accepted_scene_still(product.PRODUCT_ROOT, ch["id"])
            path.parent.mkdir(parents=True, exist_ok=True)
            Image.new("RGB", SCENE_SIZE, (8, 8, 8)).save(path, format="PNG")
    import qa_check
    assert qa_check.main(["--post-build"]) == 0
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `cd ~/tpt_product && python3 -m pytest tests/test_qa_post_build.py -k scene -v`

Expected: FAIL

- [ ] **Step 3: Implement QA + print hook**

`qa_check.py`:

```python
def find_missing_scene_stills() -> list[str]:
    if getattr(PRODUCT, "challenge_layout", "card") != "scene_overlay":
        return []
    from image_paths import accepted_scene_still, is_valid_scene_png
    from product import PRODUCT_ROOT
    missing = []
    for room in PRODUCT.rooms:
        for ch in room["challenges"]:
            path = accepted_scene_still(PRODUCT_ROOT, ch["id"])
            if not is_valid_scene_png(path):
                missing.append(str(path))
    return missing
```

In `--post-build`, after `find_missing_outputs()`:

```python
scene_missing = find_missing_scene_stills()
if scene_missing:
    print("QA CHECK FAILED (missing or invalid scene stills):")
    ...
    return 1
```

`build_pdfs.py` printable loop, after the question:

```python
if getattr(PRODUCT, "challenge_layout", "card") == "scene_overlay":
    from image_paths import accepted_scene_still
    from product import PRODUCT_ROOT
    still = accepted_scene_still(PRODUCT_ROOT, ch["id"])
    if still.is_file():
        if pdf.get_y() > 160:
            pdf.add_page()
        pdf.image(str(still), w=90)
        pdf.ln(3)
```

- [ ] **Step 4: Run template tests**

Run: `cd ~/tpt_product && python3 -m pytest tests/ -q --ignore=.worktrees`

Expected: all PASS. Do **not** run `build_sites.py` for the template SKU and do **not** deploy it.

---

### Task 5: Port overlay diffs into product 38 (keep `single_lab`)

**Files:**
- Modify: `~/tpt_product38/product.py`, `image_paths.py`, `build_sites.py`, `build_pdfs.py`, `qa_check.py`, `product_spec.yaml`
- Test: `~/tpt_product38/tests/test_product.py`, `test_image_paths.py`, `test_build_sites.py`, `test_qa_post_build.py`, `test_three_shrink.py`

**Interfaces:** Same as Tasks 1–4. Keep `site_hub`, `_room_badge` (“Lock n of 3”), `challenge_media_html` for card+clips, Halloween unlock continue labels. Overlay pages: `challenge_media_html` must return `""` and never emit `<video>`.

- [ ] **Step 1: Write/adjust failing tests in 38**

- `test_product.py`: default `challenge_layout == "card"`; load `scene_overlay`; reject unknown.
- `test_image_paths.py`: scene path helpers (keep existing clip path tests).
- `test_build_sites.py`: default smoke still has no overlay; add overlay test; when overlay + leftover clip files, challenge HTML has **no** `<video>` and no `challenge-clip`.
- `test_qa_post_build.py`: clip-B requirement stays **only** when `clips.enabled`; overlay requires valid scene PNGs; overlay + clips off does **not** require still B.
- `test_three_shrink.py`: `clips["enabled"] is False` and `challenge_layout == "scene_overlay"`.

- [ ] **Step 2: Run 38 tests to see failures**

Run: `cd ~/tpt_product38 && python3 -m pytest tests/test_product.py tests/test_image_paths.py tests/test_build_sites.py tests/test_qa_post_build.py tests/test_three_shrink.py -q --ignore=.worktrees`

Expected: FAIL until ported.

- [ ] **Step 3: Port code; set spec flags**

Copy helper implementations from template. In `build_sites.py` challenge loop, branch on overlay vs existing card+`challenge_media_html`. Overlay CSS only when flag on.

`write_assets`: copy scenes when overlay; copy clips only when `clips.enabled` (38 will be off).

`build_pdfs.py`:

```python
def _print_stimulus(challenge_id: str):
    if getattr(PRODUCT, "challenge_layout", "card") == "scene_overlay":
        from image_paths import accepted_scene_still
        return accepted_scene_still(PRODUCT_ROOT, challenge_id)
    if (PRODUCT.clips or {}).get("enabled"):
        return accepted_clip_still(PRODUCT_ROOT, challenge_id, "b")
    return None
```

Embed `_print_stimulus(ch["id"])` when the file exists.

`product_spec.yaml`:

```yaml
challenge_layout: scene_overlay
clips:
  enabled: false
```

`qa_check.py`: add `find_missing_scene_stills`; keep `find_missing_clip_stills` gated on clips.

- [ ] **Step 4: Re-run the 38 tests in Step 2**

Expected: those modules PASS except listing/content tests still expecting clip copy (Task 6).

---

### Task 6: Product 38 copy + `scene_prompts.py`

**Files:**
- Create: `~/tpt_product38/scene_prompts.py`
- Create: `~/tpt_product38/tests/test_scene_prompts.py`
- Modify: `escape_room_content.py`, `build_listing.py`, `build_pdfs.py` (clip chrome strings), `tests/test_build_listing.py`
- Leave unused: `clip_prompts.py`, `tests/test_clip_prompts.py`, `scripts/stitch_challenge_clips.py`

**Interfaces:**
- Produces: `SCENE_STYLE: str`, `SCENE_STILLS: dict[str, str]`, `scene_ids() -> list[str]` covering `1A`…`3D`
- Listing/print/teacher notes must not promise twelve videos, “watch the clip”, or “black-and-white”

- [ ] **Step 1: Failing tests**

```python
def test_scene_prompts_cover_twelve_ids():
    from scene_prompts import SCENE_STILLS, scene_ids
    assert scene_ids() == [
        "1A", "1B", "1C", "1D", "2A", "2B", "2C", "2D", "3A", "3B", "3C", "3D"
    ]
    for cid in scene_ids():
        prompt = SCENE_STILLS[cid]
        assert "right third" in prompt.lower()
        assert "no text" in prompt.lower()
```

Update listing test: replace silent-video / clip-still assertions with overlay language, still `assert "black-and-white" not in text.lower()`.

- [ ] **Step 2: Run to verify fail**

Run: `cd ~/tpt_product38 && python3 -m pytest tests/test_scene_prompts.py tests/test_build_listing.py -q --ignore=.worktrees`

- [ ] **Step 3: Implement prompts and copy**

`scene_prompts.py` STYLE prefix includes: flat educational hybrid, Halloween haunted lab, eggplant `#2C1B3D`, pumpkin `#E07A1A`, lab green, no photorealism, no 3D, no headscarves/burkas/hijabs, no logos/UI, absolutely no text/letters/numbers, 16:9 full-bleed, **quiet right third** (no critical subject under the pane), left two-thirds hold the phenomenon, must read as a print stimulus.

One still per lock (not reuse clip still B):

| ID | Subject |
|---|---|
| 1A | Pumpkin, water glass, air balloon, painted ghost on wall |
| 1B | Empty-looking purple flask with faint air particles, ghost shrug |
| 1C | White mist rolling across pumpkin and purple flask |
| 1D | Students shrinking toward giant purple flask mouth |
| 2A | Sugar grains mixing into swirling purple potion |
| 2B | Ghost tasting a sweet purple droplet |
| 2C | Pumpkin-spice sprayer plunger pushed, compressed air remains |
| 2D | Tiny students among mixed sugar/water dots in flask world |
| 3A | Mist rising from open flask mouth |
| 3B | Sugar crystals forming on inner flask glass |
| 3C | Corked flask unchanged beside open flask with lower liquid, moon |
| 3D | Montage pumpkin + potion + mist + crystals; students sizing up |

Copy changes (IDs/codes/science unchanged):

- Intros: “Watch each clip” → look at the lab scene / four locks, then unlock.
- 1A stem: “The clip shows” → “The scene shows”.
- Teacher notes: scene stills, not silent clips.
- Teacher guide / recording / printable lock help: look at the scene still, pick A–D. Not “watch the silent clip”.
- Listing: drop “Short silent videos…”. What’s Included: “Print + Google Site twin (same puzzles, print twin with the same scene still per lock)”.

- [ ] **Step 4: Re-run listing + scene prompt tests**

Expected: PASS

---

### Task 7: Generate and accept 12 scene stills

**Files:**
- Create: `~/tpt_product38/assets/generated/accepted/scenes/{1A,1B,1C,1D,2A,2B,2C,2D,3A,3B,3C,3D}.png`

**Interfaces:**
- Consumes: `scene_prompts.SCENE_STILLS`
- Produces: twelve real PNG files, `is_valid_scene_png` true

- [ ] **Step 1: Generate**

For each id, Cursor `GenerateImage` with `aspect_ratio: "16:9"`, `filename: "{id}.png"`, description = `SCENE_STILLS[id]`. User asked for these images.

- [ ] **Step 2: Normalize with Pillow**

```bash
python3 - <<'PY'
from pathlib import Path
from image_paths import accepted_scene_still, is_valid_scene_png, normalize_scene_png
from scene_prompts import scene_ids
root = Path("/home/ross/tpt_product38")
# For each generated file (Cursor output path or dest), normalize into accepted/scenes/{id}.png
for cid in scene_ids():
    dest = accepted_scene_still(root, cid)
    assert dest.is_file(), cid
    if not is_valid_scene_png(dest):
        normalize_scene_png(dest, dest)
    assert is_valid_scene_png(dest), cid
    print("ok", cid, dest.stat().st_size)
PY
```

Do not delete `accepted/clips/`.

---

### Task 8: Build, QA, deploy product 38 only

**Files:** `~/tpt_product38/output/**`, Pages repo `rb15297/haunted-particle-lab`

- [ ] **Step 1: Full build**

```bash
cd ~/tpt_product38
python3 -m pytest tests/ -q --ignore=.worktrees
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

Expected: pytest green; QA OK; site challenge HTML has overlay + `assets/scenes/{id}.png`; no challenge `<video>`; printable uses those stills; hasher and `7864-8965-7489` unchanged.

- [ ] **Step 2: Confirm `google_site_url`**

Already `https://rb15297.github.io/haunted-particle-lab/`. Rebuild PDFs after deploy if needed.

- [ ] **Step 3: Deploy student site only**

Clone existing `rb15297/haunted-particle-lab`, keep `.git`, replace tree with `output/escape_room_site/`, `touch .nojekyll`, short README (student site only — no teacher PDFs), commit with prior author env vars (no `git config`), `git push origin HEAD`.

Do **not** run `update_site_videos.sh` (unlock MP4s are not invented).

- [ ] **Step 4: Verify HTTP 200**

```bash
curl -s -o /dev/null -w '%{http_code}\n' https://rb15297.github.io/haunted-particle-lab/
```

Expected: `200`. Poll if Pages is propagating.

- [ ] **Step 5: Stop and ask for unlock videos**

Prompt the human. Wait. Do not invent MP4s. If video 1 already exists, it belongs at `~/tpt_product38/assets/generated/accepted/celebration-video.mp4` (not under `clips/`). Then Drive, then TPT listing — ask and wait. Price `$7.99`.

---

## Self-review

1. **Spec coverage:** Flag + default card identical; overlay CSS/QA gated; scene paths; 12 stills; print same stills; right pane + ~900px stack; landing/intro/unlock/finale unchanged; clips unused; no other SKU rebuild; Pages student-only; ask/wait videos → Drive → listing; PE list; python3; no hardcoded titles.
2. **Placeholders:** none.
3. **Types:** `challenge_layout: str`, `accepted_scene_still(product_root, challenge_id) -> Path`, `is_valid_scene_png(path) -> bool`.
