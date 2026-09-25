# Year-Series Overlay Upgrade Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Land overlay unlock/finale in the template, plus a Cursor skill and queue, so an agent can upgrade one shipped year-series Google Site at a time without hotspots, Drive, or TPT listing work.

**Architecture:** Template `build_sites.py` already emits overlay challenge pages when `challenge_layout: scene_overlay`. This plan ports Candlewick overlay-unlock helpers (`_locked_unlock_bg`, `_room_unlock_video`, `_celebrate_html`, locked-still swap JS) into that same file, gated on the flag so `card` HTML stays unchanged. A skill and queue file describe the later per-SKU loop; this plan does **not** upgrade `~/tpt_product4`–`37`.

**Tech Stack:** Python 3, pytest, PyYAML, Pillow, Playwright-free HTML assertions, Cursor GenerateImage (later, via the skill), GitHub Pages (later, via the skill).

## Global Constraints

- Spec of record: `~/tpt_product/docs/superpowers/specs/2026-09-17-year-series-overlay-upgrade-design.md`.
- Work in `~/tpt_product` for this plan. Do not deploy or rebuild any numbered product.
- `challenge_layout` allowed values: `card` (default), `scene_overlay`. Omit/blank = `card`.
- When `card`, unlock HTML stays the centered lock-panel (including today’s `unlock_still_only` figure). Overlay unlock CSS/JS only when the flag is on.
- Overlay unlock load background: `unlock_locked_still` if accepted, else `rooms/room{n}.png`, else first challenge scene still.
- On success: swap scene to `unlock_still`, or play `unlock_video` covering the scene. Never play shared `celebration.mp4` when `unlock_still_only: true`.
- No `.scene-hotspot`. Year-series upgrades do not add `tries`. Caption CSS max-width is `50%` if caption CSS is present.
- Overlay scene: `max-width: none` on `.scene-bg .celebrate-scene` / `.final-scene` (no 360px thumb).
- Use `python3`. Never hardcode title / grade / colors / filenames in `build_*.py`.
- `pe_strip` remains a YAML list.
- No git commit unless the human explicitly asked. Skip every Commit step otherwise.
- Do not invent MP4s. Do not publish Drive. Do not draft TPT listings.

## File map

| File | Role |
|---|---|
| `~/tpt_product/tests/test_build_sites.py` | Overlay unlock/finale/video tests; caption 50%; unlock page is overlay when flag on |
| `~/tpt_product/build_sites.py` | Helpers, overlay CSS/JS, overlay unlock + final HTML, copy locked/video assets |
| `~/tpt_product/.cursor/skills/tpt-overlay-upgrade/SKILL.md` | One-SKU upgrade skill |
| `~/tpt_product2/.cursor/skills/tpt-overlay-upgrade/SKILL.md` | Workspace mirror |
| `~/tpt_product/docs/overlay_upgrade_queue.md` | 32-SKU status table |
| `~/tpt_product/.cursor/skills/tpt-escape-room-template/SKILL.md` | Pointer row to overlay-upgrade |
| `~/tpt_product2/.cursor/skills/tpt-escape-room-template/SKILL.md` | Same pointer on workspace copy |

Reference (read, do not copy wholesale onto other products): `~/tpt_product38/build_sites.py` (`_overlay_shell`, `_room_unlock_video`, `_locked_unlock_bg`, `_celebrate_html`, overlay CSS from `body.scene-overlay .scene-pane .lock-panel` through final-scene video rules, `showCelebrate` / `initFinal` overlay branches, overlay `unlock.html` / `final.html`, `write_assets` unlock keys).

---

### Task 1: Failing overlay-unlock tests

**Files:**
- Modify: `~/tpt_product/tests/test_build_sites.py`
- Test: `~/tpt_product/tests/test_build_sites.py`

**Interfaces:**
- Consumes: existing `_site_product(tmp_path, monkeypatch)` and `_set_challenge_layout(tmp_path, layout)` in this file; `build_sites.main()`; `image_paths.paths_for_root`
- Produces: tests that fail until Task 2 implements overlay unlock HTML/CSS/JS

- [ ] **Step 1: Change the existing overlay unlock assertion**

In `test_scene_overlay_emits_background_and_pane`, replace:

```python
    unlock = (tmp_path / "output" / "escape_room_site" / "room1" / "unlock.html").read_text()
    assert "scene-overlay" not in unlock
```

with:

```python
    unlock = (tmp_path / "output" / "escape_room_site" / "room1" / "unlock.html").read_text()
    assert "scene-overlay" in unlock
    assert "scene-bg" in unlock
    assert "scene-pane" in unlock
```

- [ ] **Step 2: Change caption max-width assertion to 50%**

In `test_scene_overlay_with_tries_emits_caption`, replace the 62% check with:

```python
    assert "max-width:50%" in css or "max-width: 50%" in css
    assert "max-width:62%" not in css and "max-width: 62%" not in css
```

- [ ] **Step 3: Add overlay locked-still + video tests**

Append these tests (reuse `_site_product` / `_set_challenge_layout` already in the file):

```python
def test_overlay_unlock_uses_locked_still_then_celebrate(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    content = (tmp_path / "escape_room_content.py").read_text()
    content = content.replace(
        '"code": "1"}',
        '"code": "1", "unlock_still_only": True, '
        '"unlock_still": "unlock-room1.png", '
        '"unlock_locked_still": "unlock-locked-room1.png"}',
        1,
    )
    (tmp_path / "escape_room_content.py").write_text(content)
    _set_challenge_layout(tmp_path, "scene_overlay")
    from image_paths import paths_for_root
    from PIL import Image
    paths = paths_for_root(tmp_path)
    paths["accepted"].mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (1280, 720), (20, 30, 40)).save(
        paths["accepted"] / "unlock-locked-room1.png", format="PNG"
    )
    Image.new("RGB", (1280, 720), (50, 40, 20)).save(
        paths["accepted"] / "unlock-room1.png", format="PNG"
    )
    import build_sites
    assert build_sites.main() == 0
    unlock = (tmp_path / "output" / "escape_room_site" / "room1" / "unlock.html").read_text()
    css = (tmp_path / "output" / "escape_room_site" / "assets" / "styles.css").read_text()
    js = (tmp_path / "output" / "escape_room_site" / "assets" / "room.js").read_text()
    assert "scene-overlay" in unlock
    assert "data-locked-src" in unlock
    assert "unlock-locked-room1.png" in unlock
    assert "unlock-room1.png" in unlock
    assert "data-celebrate" in unlock
    assert "<video" not in unlock
    locked_at = unlock.find("unlock-locked-room1.png")
    open_at = unlock.find("unlock-room1.png")
    assert locked_at < open_at
    assert "max-width: none" in css
    assert "backgroundImage" in js
    copied = (
        tmp_path / "output" / "escape_room_site" / "assets" / "unlock-locked-room1.png"
    )
    assert copied.is_file()
    final = (tmp_path / "output" / "escape_room_site" / "final.html").read_text()
    assert "scene-overlay" in final
    assert "data-final" in final
    assert "scene-bg" in final


def test_overlay_unlock_video_beats_celebration_mp4(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    content = (tmp_path / "escape_room_content.py").read_text()
    content = content.replace(
        '"code": "1"}',
        '"code": "1", "unlock_still_only": True, '
        '"unlock_still": "unlock-room1.png", '
        '"unlock_locked_still": "unlock-locked-room1.png", '
        '"unlock_video": "unlock-room1.mp4"}',
        1,
    )
    (tmp_path / "escape_room_content.py").write_text(content)
    _set_challenge_layout(tmp_path, "scene_overlay")
    from image_paths import paths_for_root
    from PIL import Image
    paths = paths_for_root(tmp_path)
    paths["accepted"].mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (1280, 720), (20, 30, 40)).save(
        paths["accepted"] / "unlock-locked-room1.png", format="PNG"
    )
    Image.new("RGB", (1280, 720), (50, 40, 20)).save(
        paths["accepted"] / "unlock-room1.png", format="PNG"
    )
    (paths["accepted"] / "unlock-room1.mp4").write_bytes(b"not-a-real-mp4")
    (paths["accepted"] / "celebration.mp4").write_bytes(b"not-a-real-mp4")
    import build_sites
    assert build_sites.main() == 0
    unlock = (tmp_path / "output" / "escape_room_site" / "room1" / "unlock.html").read_text()
    assert "unlock-room1.mp4" in unlock
    assert "<video" in unlock
    assert "celebration.mp4" not in unlock
    copied = tmp_path / "output" / "escape_room_site" / "assets" / "unlock-room1.mp4"
    assert copied.is_file()


def test_card_unlock_is_not_overlay(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    import build_sites
    assert build_sites.main() == 0
    unlock = (tmp_path / "output" / "escape_room_site" / "room1" / "unlock.html").read_text()
    css = (tmp_path / "output" / "escape_room_site" / "assets" / "styles.css").read_text()
    assert "scene-overlay" not in unlock
    assert "data-locked-src" not in unlock
    assert ".scene-pane" not in css
```

Keep `test_unlock_still_only_skips_celebration_video` as-is (still asserts no `<video>` on room1 when still-only and no room mp4).

- [ ] **Step 4: Run tests to verify they fail**

Run:

```bash
cd ~/tpt_product && python3 -m pytest tests/test_build_sites.py::test_scene_overlay_emits_background_and_pane tests/test_build_sites.py::test_scene_overlay_with_tries_emits_caption tests/test_build_sites.py::test_overlay_unlock_uses_locked_still_then_celebrate tests/test_build_sites.py::test_overlay_unlock_video_beats_celebration_mp4 tests/test_build_sites.py::test_card_unlock_is_not_overlay -v
```

Expected: FAIL on overlay unlock assertions (`scene-overlay` missing from unlock.html, `data-locked-src` missing, caption still 62%, new tests fail with missing `data-locked-src` / `unlock-locked-room1.png`). `test_card_unlock_is_not_overlay` may PASS already.

- [ ] **Step 5: Commit only if the human asked**

```bash
# Skip unless the human explicitly asked to commit.
```

---

### Task 2: Template overlay unlock in `build_sites.py`

**Files:**
- Modify: `~/tpt_product/build_sites.py`
- Test: `~/tpt_product/tests/test_build_sites.py`

**Interfaces:**
- Consumes: `PRODUCT.challenge_layout`, `ROOMS`, `paths_for_root`, `accepted_room`, `accepted_scene_still`, `_is_scene_overlay()`
- Produces:
  - `_accepted_named(name: str | None) -> Path | None`
  - `_room_unlock_video(room: dict) -> Path | None`
  - `_asset_href(name: str, root_prefix: str) -> str`
  - `_locked_unlock_bg(room: dict, root_prefix: str) -> str`
  - `_celebrate_html(room: dict, root_prefix: str) -> str`
  - `_overlay_shell(background_url, pane_inner, bg_inner="", bg_attrs="") -> str` with `data-locked-src`
  - Overlay unlock + overlay final HTML when `_is_scene_overlay()`
  - `write_assets` copies `unlock_still`, `unlock_locked_still`, `unlock_video` (and `_room_unlock_video` hits)

- [ ] **Step 1: Add helpers after `_is_scene_overlay`**

Keep `from pathlib import Path` (already imported). Add:

```python
def _accepted_named(name: str | None) -> Path | None:
    if not name:
        return None
    path = paths_for_root(PRODUCT_ROOT)["accepted"] / Path(str(name)).name
    return path if path.is_file() else None


def _room_unlock_video(room: dict) -> Path | None:
    named = _accepted_named(room.get("unlock_video"))
    if named:
        return named
    candidates: list[str] = []
    still = room.get("unlock_still")
    if still:
        stem = Path(str(still)).stem
        candidates.extend([f"{stem}.mp4", f"{stem}-video.mp4"])
        if stem.startswith("unlock-"):
            candidates.append(f"unlocked-{stem[len('unlock-'):]}.mp4")
    locked = room.get("unlock_locked_still")
    if locked:
        locked_stem = Path(str(locked)).stem
        if locked_stem.startswith("unlock-locked-"):
            candidates.append(
                f"unlocked-{locked_stem[len('unlock-locked-'):]}.mp4"
            )
    for candidate in candidates:
        found = _accepted_named(candidate)
        if found:
            return found
    return None


def _asset_href(name: str, root_prefix: str) -> str:
    return f"{root_prefix}/assets/{name}" if root_prefix else f"assets/{name}"


def _locked_unlock_bg(room: dict, root_prefix: str) -> str:
    locked = _accepted_named(room.get("unlock_locked_still"))
    if locked:
        return _asset_href(locked.name, root_prefix)
    n = room["number"]
    if accepted_room(PRODUCT_ROOT, n).is_file():
        return _asset_href(f"rooms/room{n}.png", root_prefix)
    first_id = room["challenges"][0]["id"]
    if accepted_scene_still(PRODUCT_ROOT, first_id).is_file():
        return _asset_href(f"scenes/{first_id}.png", root_prefix)
    return ""


def _celebrate_html(room: dict, root_prefix: str) -> str:
    paths = paths_for_root(PRODUCT_ROOT)
    still_only = bool(room.get("unlock_still_only"))
    still_src = _accepted_named(room.get("unlock_still"))
    still_name = still_src.name if still_src else None
    room_video = _room_unlock_video(room)
    if room_video:
        poster = ""
        if still_name:
            poster = f' poster="{_asset_href(still_name, root_prefix)}"'
        elif paths["accepted_celebration"].is_file():
            poster = f' poster="{_asset_href("celebration.png", root_prefix)}"'
        return (
            '<figure class="celebrate-scene" hidden data-celebrate>'
            f'<video src="{_asset_href(room_video.name, root_prefix)}"{poster} muted playsinline '
            'preload="auto" aria-label="Room unlocked celebration"></video>'
            "</figure>"
        )
    cele_video = paths["accepted"] / "celebration.mp4"
    if still_only:
        img = still_name or (
            "celebration.png" if paths["accepted_celebration"].is_file() else None
        )
        if not img:
            return ""
        return (
            '<figure class="celebrate-scene" hidden data-celebrate>'
            f'<img src="{_asset_href(img, root_prefix)}" alt="" width="1024" height="1024" loading="lazy">'
            "</figure>"
        )
    if cele_video.is_file():
        poster = (
            f' poster="{_asset_href("celebration.png", root_prefix)}"'
            if paths["accepted_celebration"].is_file()
            else ""
        )
        return (
            '<figure class="celebrate-scene" hidden data-celebrate>'
            f'<video src="{_asset_href("celebration.mp4", root_prefix)}"{poster} muted playsinline '
            'preload="auto" aria-label="Room unlocked celebration"></video>'
            "</figure>"
        )
    if paths["accepted_celebration"].is_file():
        img = still_name or "celebration.png"
        return (
            '<figure class="celebrate-scene" hidden data-celebrate>'
            f'<img src="{_asset_href(img, root_prefix)}" alt="" width="1024" height="1024" loading="lazy">'
            "</figure>"
        )
    return ""
```

Replace `_overlay_shell` with:

```python
def _overlay_shell(
    background_url: str,
    pane_inner: str,
    bg_inner: str = "",
    bg_attrs: str = "",
) -> str:
    style = (
        f' style="background-image:url(\'{background_url}\')"'
        if background_url
        else ""
    )
    locked = (
        f' data-locked-src="{_esc(background_url)}"' if background_url else ""
    )
    return f"""
<div class="scene-bg"{style}{locked}{bg_attrs}>{bg_inner}</div>
<aside class="scene-pane">
{pane_inner}
</aside>
"""
```

Existing `_overlay_shell(bg, pane)` call sites stay valid.

- [ ] **Step 2: Overlay CSS — caption 50% and unlock scene fill**

In `_OVERLAY_CSS`, set caption `max-width: 50%;` (replace `62%`). Append:

```css
body.scene-overlay .scene-pane .lock-panel {
  background: transparent;
  box-shadow: none;
  text-align: left;
  padding: 0;
  max-width: none;
}
body.scene-overlay .scene-bg .celebrate-scene,
body.scene-overlay .scene-bg .final-scene {
  position: absolute;
  inset: 0;
  margin: 0;
  width: 100%;
  height: 100%;
  max-width: none;
  max-height: none;
  border-radius: 0;
  background: #111;
}
body.scene-overlay .scene-bg .celebrate-scene img,
body.scene-overlay .scene-bg .celebrate-scene video,
body.scene-overlay .scene-bg .final-scene img,
body.scene-overlay .scene-bg .final-scene video {
  display: block;
  width: 100%;
  height: 100%;
  max-height: none;
  object-fit: cover;
  border-radius: 0;
}
```

- [ ] **Step 3: Overlay JS — query celebrate on the document; swap scene background**

In `_room_js` `initUnlock`, change `const celebrate = panel.querySelector("[data-celebrate]");` to `const celebrate = document.querySelector("[data-celebrate]");` and add `const sceneBg = document.querySelector(".scene-bg");`. Replace `showCelebrate` with:

```javascript
    function showCelebrate(on) {{
      const vid = celebrate && celebrate.querySelector("video");
      const img = celebrate && celebrate.querySelector("img");
      if (on) {{
        if (vid && celebrate) {{
          celebrate.removeAttribute("hidden");
          const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
          if (reduce) {{
            vid.pause();
            vid.currentTime = 0;
          }} else {{
            vid.currentTime = 0;
            vid.play().catch(() => {{}});
          }}
        }} else if (sceneBg && img) {{
          sceneBg.style.backgroundImage = `url("${{img.getAttribute("src")}}")`;
          if (celebrate) celebrate.setAttribute("hidden", "");
        }} else if (celebrate) {{
          celebrate.removeAttribute("hidden");
        }}
      }} else {{
        if (sceneBg && sceneBg.dataset.lockedSrc) {{
          sceneBg.style.backgroundImage = `url("${{sceneBg.dataset.lockedSrc}}")`;
        }}
        if (celebrate) {{
          celebrate.setAttribute("hidden", "");
          if (vid) {{
            vid.pause();
            vid.currentTime = 0;
          }}
        }}
      }}
    }}
```

In `initFinal`, after `burstConfetti();`, add overlay media handling (keep existing card `final-scene` visible for non-overlay):

```javascript
      const media = root.querySelector("[data-final-media]");
      const sceneBg = root.querySelector(".scene-bg");
      const vid = media && media.querySelector("video");
      const img = media && media.querySelector("img");
      if (vid && media) {{
        media.removeAttribute("hidden");
        const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        if (!reduce) {{
          vid.currentTime = 0;
          vid.play().catch(() => {{}});
        }}
      }} else if (sceneBg && img) {{
        sceneBg.style.backgroundImage = `url("${{img.getAttribute("src")}}")`;
      }} else if (media) {{
        media.removeAttribute("hidden");
      }}
```

- [ ] **Step 4: Overlay unlock + final HTML; copy assets**

In `build_room_pages`, replace the inline `celebrate = ""` / still_only / cele_video block with `celebrate = _celebrate_html(room, "..")`. Then if `_is_scene_overlay()`:

Build `panel` as the current lock-panel inner HTML **without** `{celebrate}` inside the panel (celebrate goes in `bg_inner`). Use `_overlay_shell(_locked_unlock_bg(room, ".."), panel, bg_inner=celebrate)` and `_layout(..., body_class="scene-overlay")`. Else keep the current card `unlock_body` that includes `{celebrate}` inside the lock-panel.

In `build_final`, keep the existing card `final.html` when not overlay. When `_is_scene_overlay()`:

```python
        overlay_scene = ""
        if final_scene:
            overlay_scene = final_scene.replace(
                '<figure class="final-scene">',
                '<figure class="final-scene" hidden data-final-media>',
                1,
            )
        locked_bg = _locked_unlock_bg(ROOMS[-1], "") if ROOMS else ""
        pane = f"""
  <h1>You escaped!</h1>
  <p>{_esc(PRODUCT.subtitle)}</p>
  <div data-final-gate>
    <p>Finish unlocking every room first, then return here.</p>
    <a class="btn" href="room1/index.html">Back to Room 1</a>
  </div>
  <div data-final-win hidden>
    <h2>Master unlock</h2>
    <p class="room-code" style="opacity:1">{_esc(PRODUCT.master_code)}</p>
    <p class="muted">Great teamwork — your class cracked the lockdown.</p>
  </div>
"""
        inner = _overlay_shell(locked_bg, pane, bg_inner=overlay_scene)
        body = (
            f'<div class="final-beat" data-final data-rooms=\'{json.dumps(room_nums)}\'>'
            f"{inner}</div>"
        )
        (site_root / "final.html").write_text(
            _layout("Final unlock", body, body_class="scene-overlay"),
            encoding="utf-8",
        )
        return
```

In `write_assets`, replace the loop that only copies `unlock_still` with:

```python
    for room in ROOMS:
        for key in ("unlock_still", "unlock_locked_still", "unlock_video"):
            raw = room.get(key)
            if not raw:
                continue
            src = paths["accepted"] / Path(str(raw)).name
            if src.is_file():
                shutil.copy2(src, assets / src.name)
        video = _room_unlock_video(room)
        if video:
            shutil.copy2(video, assets / video.name)
```

- [ ] **Step 5: Run tests to verify they pass**

Run:

```bash
cd ~/tpt_product && python3 -m pytest tests/test_build_sites.py -v
```

Expected: PASS (including card tests: no overlay CSS when flag off).

- [ ] **Step 6: Commit only if the human asked**

```bash
# Skip unless the human explicitly asked to commit.
```

---

### Task 3: Skill, queue, and escape-room pointer

**Files:**
- Create: `~/tpt_product/.cursor/skills/tpt-overlay-upgrade/SKILL.md`
- Create: `~/tpt_product2/.cursor/skills/tpt-overlay-upgrade/SKILL.md` (identical)
- Create: `~/tpt_product/docs/overlay_upgrade_queue.md`
- Modify: `~/tpt_product/.cursor/skills/tpt-escape-room-template/SKILL.md` (When to use table)
- Modify: `~/tpt_product2/.cursor/skills/tpt-escape-room-template/SKILL.md` (same row)
- Modify: `~/tpt_product/docs/superpowers/specs/2026-09-17-year-series-overlay-upgrade-design.md` (status line)

**Interfaces:**
- Consumes: spec `2026-09-17-year-series-overlay-upgrade-design.md`; Task 2 overlay unlock in template
- Produces: agent-facing skill + queue statuses `pending` | `overlay live` | `videos asked` | `videos live`

- [ ] **Step 1: Write the skill (both copies)**

Write this exact file to both skill paths:

```markdown
---
name: tpt-overlay-upgrade
description: >
  Upgrade one shipped TPT Google Site year-series escape room to scene_overlay
  (full-bleed still + frosted pane, overlay unlocks, no hotspots). Use when the
  user says "upgrade next overlay", "upgrade product N to overlay", or
  "overlay upgrade workflow". Not for new SKUs, minis, Candlewick, PPTX,
  Adventure Trail, Drive, or TPT listings.
---

# Overlay upgrade (year-series Google Sites)

## When to use

| Intent | Skill |
|---|---|
| Upgrade one existing year-series Site to overlay | **this skill** |
| Build / QA / Pages mechanics | `tpt-escape-room-template` |
| New product from research | `tpt-product-studio` then escape-room template |

Read first:

- `~/tpt_product/docs/superpowers/specs/2026-09-17-year-series-overlay-upgrade-design.md`
- `~/tpt_product/docs/overlay_upgrade_queue.md`

## Hard gates

- One SKU per pass. Never start N+1 in the same pass.
- If `~/tpt_product/tests/test_build_sites.py` lacks `test_overlay_unlock_uses_locked_still_then_celebrate`, stop and land template overlay-unlock first. Do **not** deploy a numbered product in that pass.
- Skip: `tpt_product38` (Candlewick), `39`/`40` minis, PPTX, abandoned `3`, superseded Waves `tpt_product2`, Adventure Trail.
- Do not change puzzles, digits, codes, titles, slugs, or Pages repo names.
- No hotspots / `tries`. A–D stay in the pane.
- No Drive. No TPT listing. Ask for videos after Pages HTTP 200, then wait.
- Surgical port of overlay diffs. Do not overwrite `build_sites.py`. Do not `cp *.py` between `tpt_productN` folders.
- `python3`. Never hardcode title/grade/colors/filenames in `build_*.py`.
- Workspace may be `tpt_product2`; writes to `~/tpt_productN` need unrestricted permissions.
- No git commit unless the human asks.

## Pick the SKU

- Named folder if the human said “upgrade product N”.
- Else the first queue row with status `pending`.
- Confirm title + `google_site_url` from that product’s `product_spec.yaml`. Stop if `delivery_format` is not `google_site`.

## Per-SKU loop

Work in `~/tpt_productN`.

1. Port overlay challenge + overlay unlock diffs from `~/tpt_product` into this product’s `product.py`, `image_paths.py`, `build_sites.py`, `build_pdfs.py`, `qa_check.py`, and matching tests. Keep `site_hub: rooms`.
2. In `product_spec.yaml` set `challenge_layout: scene_overlay`. Do not change `delivery_format`, `google_site_url`, `site_hub`, titles, colors, or `pe_strip`.
3. In `escape_room_content.py`, each room `n` (1–4) gets:
   - `unlock_still_only: true`
   - `unlock_locked_still: unlock-locked-room{n}.png`
   - `unlock_still: unlock-room{n}.png`
   - `unlock_video: unlock-room{n}.mp4` (reserved; copy only if the file exists)
   Keep every challenge id, prompt, choices, digits, answer, and room code.
4. **Art:** copy `room{n}.png` → challenge scene IDs; GenerateImage four locked unlock stills only; copy each `unlock-locked-room{n}.png` → `unlock-room{n}.png` (poster placeholder — no unlocked-door GenerateImage). Typical queue SKU: 4 gens.
5. Build + QA:

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

On failure: do not deploy; do not start another SKU; report the error.

6. Deploy `output/{site_dir}/` only (`.nojekyll`, no PDFs) to existing `rb15297/<kebab-slug>`. Keep `.git`. Do not create a new repo.
7. Poll `curl -s -o /dev/null -w '%{http_code}' <google_site_url>` until `200`.
8. Set queue status `overlay live`, then `videos asked`.
9. Ask the human to drop into `assets/generated/accepted/`:
   - `unlock-room1.mp4` … `unlock-room4.mp4`
   - `final.mp4`
   Then **stop**.

## Videos (later pass, after human says files are ready)

Do **not** run `~/tpt_product/scripts/update_site_videos.sh` (square 720×720). Remux overlay:

```bash
FFMPEG="${HOME}/.local/bin/ffmpeg"
command -v ffmpeg >/dev/null && FFMPEG="$(command -v ffmpeg)"
"$FFMPEG" -y -i SRC -an -c:v libx264 -pix_fmt yuv420p \
  -vf "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2" \
  -t 6 -movflags +faststart DEST
chmod 644 DEST
```

Rebuild site, redeploy student HTML, poll HTTP 200, set queue `videos live`. Missing video is not a first-deploy QA failure.

## QA when overlay is on

- `qa_check.py --post-build` exits 0
- Valid 1280×720 RGB PNG per challenge id under `accepted/scenes/`
- Challenge HTML: overlay still + pane; no challenge `<video>`
- Unlock HTML: locked still as initial scene (`data-locked-src`); success uses unlocked still or room video
- Shared `celebration.mp4` is not any room’s unlock media
```

- [ ] **Step 2: Write the queue file**

Create `~/tpt_product/docs/overlay_upgrade_queue.md`:

```markdown
# Overlay upgrade queue

Status values: `pending` · `overlay live` · `videos asked` · `videos live`

Start at the first `pending` row unless the human names a SKU.

| Folder | Title | Pages | Status |
|---|---|---|---|
| `~/tpt_product4` | Matter Particle Lockdown | https://rb15297.github.io/matter-particle-lockdown/ | pending |
| `~/tpt_product5` | Ecosystem Energy Escape | https://rb15297.github.io/ecosystem-energy-escape/ | pending |
| `~/tpt_product6` | Earth Systems Shutdown | https://rb15297.github.io/earth-systems-shutdown/ | pending |
| `~/tpt_product7` | Solar System Gravity Lock | https://rb15297.github.io/solar-system-gravity-lock/ | pending |
| `~/tpt_product8` | Rainforest Sensor Lockdown | https://rb15297.github.io/rainforest-sensor-lockdown/ | pending |
| `~/tpt_product9` | Energy Circuit Breakout | https://rb15297.github.io/energy-circuit-breakout/ | pending |
| `~/tpt_product10` | Collision Energy Crisis | https://rb15297.github.io/collision-energy-crisis/ | pending |
| `~/tpt_product11` | Earth Shapers Shutdown | https://rb15297.github.io/earth-shapers-shutdown/ | pending |
| `~/tpt_product12` | Waves Signal Lockdown | https://rb15297.github.io/waves-signal-lockdown/ | pending |
| `~/tpt_product13` | Mystery of the Moving Museum | https://rb15297.github.io/mystery-of-the-moving-museum/ | pending |
| `~/tpt_product14` | Life Cycle Rescue | https://rb15297.github.io/life-cycle-rescue/ | pending |
| `~/tpt_product16` | Weather Station Lockdown | https://rb15297.github.io/weather-station-lockdown/ | pending |
| `~/tpt_product17` | Tectonic Vault Lockdown | https://rb15297.github.io/tectonic-vault-lockdown/ | pending |
| `~/tpt_product19` | Microscopic Jungle Expedition | https://rb15297.github.io/microscopic-jungle-expedition/ | pending |
| `~/tpt_product20` | Orbit Escape | https://rb15297.github.io/orbit-escape/ | pending |
| `~/tpt_product21` | Multiplication Mission Lockdown | https://rb15297.github.io/multiplication-mission-lockdown/ | pending |
| `~/tpt_product22` | Place Value Power Plant | https://rb15297.github.io/place-value-power-plant/ | pending |
| `~/tpt_product23` | Fraction Number Line Escape | https://rb15297.github.io/fraction-number-line-escape/ | pending |
| `~/tpt_product24` | Area and Measure Breakout | https://rb15297.github.io/area-measure-breakout/ | pending |
| `~/tpt_product25` | Shape Attribute Vault | https://rb15297.github.io/shape-attribute-vault/ | pending |
| `~/tpt_product26` | Comparison Code Lockdown | https://rb15297.github.io/comparison-code-lockdown/ | pending |
| `~/tpt_product27` | Million Digit Power Plant | https://rb15297.github.io/million-digit-power-plant/ | pending |
| `~/tpt_product28` | Fraction Balance Escape | https://rb15297.github.io/fraction-balance-escape/ | pending |
| `~/tpt_product29` | Fraction Factory Breakout | https://rb15297.github.io/fraction-factory-breakout/ | pending |
| `~/tpt_product30` | Measure and Angle Breakout | https://rb15297.github.io/measure-angle-breakout/ | pending |
| `~/tpt_product31` | Expression Code Lockdown | https://rb15297.github.io/expression-code-lockdown/ | pending |
| `~/tpt_product32` | Decimal Place Power Plant | https://rb15297.github.io/decimal-place-power-plant/ | pending |
| `~/tpt_product33` | Decimal Ops Breakout | https://rb15297.github.io/decimal-ops-breakout/ | pending |
| `~/tpt_product34` | Fraction Sum Escape | https://rb15297.github.io/fraction-sum-escape/ | pending |
| `~/tpt_product35` | Fraction Factor Factory | https://rb15297.github.io/fraction-factor-factory/ | pending |
| `~/tpt_product36` | Volume Measure Vault | https://rb15297.github.io/volume-measure-vault/ | pending |
| `~/tpt_product37` | Coordinate Shape Lock | https://rb15297.github.io/coordinate-shape-lock/ | pending |
```

- [ ] **Step 3: Point the escape-room skill at this workflow**

In both copies of `tpt-escape-room-template/SKILL.md`, add a row to the **When to use** table:

```markdown
| Upgrade an existing year-series Site to overlay | `tpt-overlay-upgrade` |
```

Do not duplicate the per-SKU loop there.

- [ ] **Step 4: Mark the spec approved**

In `~/tpt_product/docs/superpowers/specs/2026-09-17-year-series-overlay-upgrade-design.md`, change:

`**Status:** specified (awaiting human review)`

to:

`**Status:** approved`

- [ ] **Step 5: Verify files exist**

Run:

```bash
test -f ~/tpt_product/.cursor/skills/tpt-overlay-upgrade/SKILL.md
test -f ~/tpt_product2/.cursor/skills/tpt-overlay-upgrade/SKILL.md
test -f ~/tpt_product/docs/overlay_upgrade_queue.md
grep -q tpt-overlay-upgrade ~/tpt_product/.cursor/skills/tpt-escape-room-template/SKILL.md
grep -q tpt-overlay-upgrade ~/tpt_product2/.cursor/skills/tpt-escape-room-template/SKILL.md
grep -c pending ~/tpt_product/docs/overlay_upgrade_queue.md
cd ~/tpt_product && python3 -m pytest tests/test_build_sites.py -q
```

Expected: all `test -f` / `grep -q` succeed; `grep -c pending` prints `32`; pytest still PASS.

- [ ] **Step 6: Commit only if the human asked**

```bash
# Skip unless the human explicitly asked to commit.
```

---

## Out of this plan

Upgrading `~/tpt_product4` (or any numbered SKU), GenerateImage art, Pages deploys, and video remux happen **after** this plan, when the human says “upgrade next overlay”. Follow `tpt-overlay-upgrade`, not extra tasks here.
