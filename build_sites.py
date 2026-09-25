#!/usr/bin/env python3
"""
Build a static HTML escape room for seller-hosted (Google Site–style) delivery.

Self-paced unlock: SHA-256 of the student's letter trail vs a build-time hash.
Never embeds cleartext answers, digit maps, or explanations in student pages.
"""
from __future__ import annotations

import hashlib
import html
import json
import shutil
from pathlib import Path

from delivery_copy import (
    SITE_HOW_TO_LINES,
    SITE_UNLOCK_FAIL,
    SITE_UNLOCK_SUCCESS,
    mission_blurb,
    site_how_to_time,
    site_unlock_prompt,
)
from image_paths import accepted_room, accepted_scene_still, paths_for_root
from product import PRODUCT, PRODUCT_ROOT

ROOMS = PRODUCT.rooms
COLORS = PRODUCT.colors


def unlock_hash(letter_trail: str) -> str:
    """SHA-256 hex digest of a letter trail (e.g. 'ABBD')."""
    return hashlib.sha256(letter_trail.encode("utf-8")).hexdigest()


def room_unlock_hash(room: dict) -> str:
    trail = "".join(ch["answer"] for ch in room["challenges"])
    return unlock_hash(trail)


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def _css_vars() -> str:
    lines = [f"  --{key.replace('_', '-')}: #{val};" for key, val in COLORS.items()]
    return ":root {\n" + "\n".join(lines) + "\n}\n"


def _styles() -> str:
    css = _css_vars() + """
*, *::before, *::after { box-sizing: border-box; }
body {
  margin: 0;
  font-family: "Trebuchet MS", "Segoe UI", sans-serif;
  background: linear-gradient(160deg, var(--bg-light), #e8eef3 50%, var(--primary-light));
  color: var(--text-dark);
  min-height: 100vh;
  overflow-x: hidden;
}
a { color: var(--primary); }
.wrap {
  max-width: 720px;
  margin: 0 auto;
  padding: 1.25rem 1rem 3rem;
}
.hero {
  background: var(--primary-dark);
  color: var(--bg-white);
  border-radius: 0 0 1.25rem 1.25rem;
  padding: 1.75rem 1.25rem 1.5rem;
  text-align: center;
  margin: -1.25rem -1rem 1.25rem;
}
.hero h1 { margin: 0.35rem 0; font-size: 1.55rem; }
.hero .tagline { color: var(--primary-light); white-space: pre-line; }
.badge {
  display: inline-block;
  background: var(--accent);
  color: var(--bg-white);
  padding: 0.25rem 0.75rem;
  border-radius: 999px;
  font-size: 0.8rem;
  font-weight: 700;
}
.card {
  background: var(--bg-white);
  border-radius: 1rem;
  padding: 1.25rem;
  box-shadow: 0 8px 24px rgba(26, 26, 46, 0.08);
  margin-bottom: 1rem;
}
.card.enter {
  animation: enter 0.28s ease-out;
}
@keyframes enter {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
.room-banner {
  color: var(--bg-white);
  border-radius: 1rem;
  padding: 1rem 1.1rem;
  margin-bottom: 1rem;
}
.room-banner h2 { margin: 0.2rem 0; }
.room-scene, .celebrate-scene, .final-scene {
  margin: 0 0 1rem;
  border-radius: 1rem;
  overflow: hidden;
  box-shadow: 0 8px 24px rgba(26, 26, 46, 0.1);
  max-width: 100%;
  width: 100%;
}
.room-scene img, .celebrate-scene img, .final-scene img {
  display: block;
  width: 100%;
  max-width: 100%;
  height: auto;
  max-height: 220px;
  object-fit: cover;
  object-position: center;
}
.celebrate-scene {
  max-width: 360px;
  margin-left: auto;
  margin-right: auto;
}
.celebrate-scene img { max-height: 200px; }
.final-scene {
  max-width: 520px;
  margin-left: auto;
  margin-right: auto;
}
.final-scene img { max-height: 200px; }
/* Force a square playback box — some Grok exports ship a bad tkhd matrix */
.celebrate-scene video, .final-scene video {
  display: block;
  width: 100%;
  max-width: 100%;
  aspect-ratio: 1 / 1;
  height: auto;
  max-height: 280px;
  object-fit: cover;
  object-position: center;
  background: #0f172a;
}
[data-final-win] {
  text-align: center;
  overflow: hidden;
}
.celebrate-scene[hidden] { display: none !important; }
.lock-panel.success .celebrate-scene:not([hidden]),
.final-beat.success .final-scene {
  animation: enter 0.35s ease-out;
}
@media (prefers-reduced-motion: reduce) {
  .lock-panel.success .celebrate-scene:not([hidden]),
  .final-beat.success .final-scene { animation: none; }
}
.progress {
  display: flex;
  gap: 0.4rem;
  flex-wrap: wrap;
  margin: 0.75rem 0 0;
}
.progress .dot {
  width: 0.85rem;
  height: 0.85rem;
  border-radius: 50%;
  background: rgba(255,255,255,0.35);
  border: 2px solid rgba(255,255,255,0.7);
  transition: background 0.2s, transform 0.2s;
}
.progress .dot.filled { background: var(--accent); transform: scale(1.1); }
.progress .dot.current { box-shadow: 0 0 0 3px rgba(241, 143, 1, 0.45); }
.choices { display: grid; gap: 0.65rem; margin-top: 1rem; }
.choice {
  appearance: none;
  border: 2px solid transparent;
  border-radius: 0.75rem;
  padding: 0.85rem 1rem;
  text-align: left;
  font: inherit;
  color: var(--bg-white);
  cursor: pointer;
  transition: transform 0.15s ease, box-shadow 0.15s ease, filter 0.15s;
}
.choice:nth-child(1) { background: var(--room1); }
.choice:nth-child(2) { background: var(--room2); }
.choice:nth-child(3) { background: var(--room3); }
.choice:nth-child(4) { background: var(--accent2); }
.choice:hover { filter: brightness(1.05); }
.choice.selected {
  transform: scale(1.03);
  box-shadow: 0 0 0 3px var(--accent);
  border-color: var(--bg-white);
}
.nav {
  display: flex;
  justify-content: space-between;
  gap: 0.75rem;
  margin-top: 1.25rem;
  flex-wrap: wrap;
}
.btn {
  display: inline-block;
  background: var(--primary);
  color: var(--bg-white);
  text-decoration: none;
  border: none;
  border-radius: 0.65rem;
  padding: 0.7rem 1.1rem;
  font: inherit;
  font-weight: 700;
  cursor: pointer;
}
.btn.accent { background: var(--accent); }
.btn.success { background: var(--success); }
.btn:disabled { opacity: 0.45; cursor: not-allowed; }
.muted { color: var(--text-medium); }
.lock-panel {
  text-align: center;
  padding: 1.5rem 1rem;
}
.lock-icon {
  font-size: 3rem;
  line-height: 1;
  display: inline-block;
  transition: transform 0.4s ease;
}
.lock-panel.success .lock-icon { transform: rotate(-20deg) scale(1.1); }
.lock-panel.fail {
  animation: shake 0.4s ease;
}
@keyframes shake {
  0%, 100% { transform: translateX(0); }
  20% { transform: translateX(-8px); }
  40% { transform: translateX(8px); }
  60% { transform: translateX(-6px); }
  80% { transform: translateX(6px); }
}
.msg { min-height: 1.5rem; margin: 0.75rem 0; font-weight: 700; }
.msg.ok { color: var(--success); }
.msg.bad { color: var(--accent2); }
.room-code {
  font-size: 2rem;
  letter-spacing: 0.2em;
  font-weight: 800;
  color: var(--accent);
  margin: 0.5rem 0 1rem;
  opacity: 0;
}
.lock-panel.success .room-code {
  animation: countin 0.6s ease forwards;
}
@keyframes countin {
  from { opacity: 0; transform: scale(0.8); }
  to { opacity: 1; transform: scale(1); }
}
.confetti {
  pointer-events: none;
  position: fixed;
  inset: 0;
  overflow: hidden;
  z-index: 20;
}
.confetti i {
  position: absolute;
  top: -10px;
  width: 8px;
  height: 12px;
  opacity: 0;
  animation: fall 1s ease-out forwards;
}
@keyframes fall {
  0% { opacity: 1; transform: translateY(0) rotate(0); }
  100% { opacity: 0; transform: translateY(100vh) rotate(540deg); }
}
.continue-wrap { display: none; margin-top: 1rem; }
.lock-panel.success .continue-wrap { display: block; }
.final-beat.success .card { animation: enter 0.5s ease; }
.how-to li { margin: 0.45rem 0; }
.meta { font-size: 0.85rem; color: var(--text-medium); margin-bottom: 0.5rem; }
@media (prefers-reduced-motion: reduce) {
  .card.enter, .lock-panel.fail, .lock-panel.success .room-code,
  .final-beat.success .card, .confetti i { animation: none !important; }
  .choice.selected { transform: none; }
  .lock-panel.success .room-code { opacity: 1; }
}
"""
    if _is_scene_overlay():
        css += _OVERLAY_CSS
    return css


_OVERLAY_CSS = """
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
body.scene-overlay .scene-caption {
  position: absolute;
  left: 4%;
  width: fit-content;
  max-width: 50%;
  bottom: 4%;
  margin: 0;
  padding: 0.45rem 0.7rem;
  background: rgba(26, 26, 46, 0.72);
  color: #E8C48A;
  font-size: 1rem;
  line-height: 1.3;
  border-radius: 0.45rem;
  pointer-events: none;
  box-sizing: border-box;
}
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
  box-shadow: none;
  overflow: hidden;
  background: transparent;
}
body.scene-overlay .scene-bg .celebrate-scene img,
body.scene-overlay .scene-bg .celebrate-scene video,
body.scene-overlay .scene-bg .final-scene img,
body.scene-overlay .scene-bg .final-scene video {
  display: block;
  width: 100%;
  height: 100%;
  max-width: none;
  max-height: none;
  aspect-ratio: auto;
  object-fit: cover;
  object-position: center;
  border-radius: 0;
  background: transparent;
}
"""


def _is_scene_overlay() -> bool:
    return getattr(PRODUCT, "challenge_layout", "card") == "scene_overlay"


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


_DEFAULT_TRY_BOXES = (
    (0.04, 0.10, 0.28, 0.38),
    (0.34, 0.10, 0.28, 0.38),
    (0.04, 0.52, 0.28, 0.38),
    (0.34, 0.52, 0.28, 0.38),
)


def _tries_list(challenge: dict) -> list[dict] | None:
    raw = challenge.get("tries")
    if not isinstance(raw, list) or len(raw) != 4:
        return None
    out = []
    for i, item in enumerate(raw):
        if not isinstance(item, dict):
            return None
        line = str(item.get("line") or "")
        box = item.get("box")
        if not (isinstance(box, (list, tuple)) and len(box) == 4):
            box = _DEFAULT_TRY_BOXES[i]
        x, y, w, h = (float(box[0]), float(box[1]), float(box[2]), float(box[3]))
        out.append({"line": line, "box": [x, y, w, h]})
    return out


def _caption_html(tries: list[dict]) -> tuple[str, str]:
    payload = _esc(json.dumps(tries, separators=(",", ":")))
    inner = '<p class="scene-caption" data-try-line hidden></p>'
    return inner, payload


def _room_js() -> str:
    fail_msg = json.dumps(SITE_UNLOCK_FAIL)
    ok_msg = json.dumps(SITE_UNLOCK_SUCCESS)
    return f"""
(function () {{
  const FAIL_MSG = {fail_msg};
  const OK_MSG = {ok_msg};

  function storageKey(room, challengeId) {{
    return `room${{room}}.ch${{challengeId}}`;
  }}
  function unlockedKey(room) {{
    return `room${{room}}.unlocked`;
  }}

  async function sha256Hex(text) {{
    const data = new TextEncoder().encode(text);
    const buf = await crypto.subtle.digest("SHA-256", data);
    return Array.from(new Uint8Array(buf))
      .map((b) => b.toString(16).padStart(2, "0"))
      .join("");
  }}

  function burstConfetti() {{
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const layer = document.createElement("div");
    layer.className = "confetti";
    document.body.appendChild(layer);
    const colors = ["#F18F01", "#3BB273", "#6C63FF", "#E67E22", "#2980B9"];
    for (let i = 0; i < 28; i++) {{
      const bit = document.createElement("i");
      bit.style.left = Math.random() * 100 + "%";
      bit.style.background = colors[i % colors.length];
      bit.style.animationDelay = (Math.random() * 0.25) + "s";
      layer.appendChild(bit);
    }}
    setTimeout(() => layer.remove(), 1200);
  }}

  function paintProgress(root) {{
    if (!root) return;
    const room = root.dataset.room;
    const ids = JSON.parse(root.dataset.challengeIds || "[]");
    const current = root.dataset.current || "";
    root.querySelectorAll(".dot").forEach((dot, i) => {{
      const id = ids[i];
      const saved = sessionStorage.getItem(storageKey(room, id));
      dot.classList.toggle("filled", !!saved);
      dot.classList.toggle("current", id === current);
    }});
  }}

  function applyTry(letter) {{
    const layer = document.querySelector("[data-tries]");
    const lineEl = document.querySelector("[data-try-line]");
    if (!layer || !lineEl) return;
    let tries = [];
    try {{ tries = JSON.parse(layer.getAttribute("data-tries") || "[]"); }} catch (e) {{ return; }}
    const idx = "ABCD".indexOf(letter);
    if (idx >= 0 && tries[idx] && tries[idx].line) {{
      lineEl.textContent = tries[idx].line;
      lineEl.removeAttribute("hidden");
    }} else {{
      lineEl.textContent = "";
      lineEl.setAttribute("hidden", "");
    }}
  }}

  function initChoices() {{
    const box = document.querySelector("[data-choices]");
    if (!box) return;
    const room = box.dataset.room;
    const challengeId = box.dataset.challengeId;
    const key = storageKey(room, challengeId);
    const buttons = [...box.querySelectorAll(".choice")];
    const saved = sessionStorage.getItem(key);
    if (saved) {{
      buttons.forEach((b) => b.classList.toggle("selected", b.dataset.letter === saved));
      applyTry(saved);
    }}
    buttons.forEach((btn) => {{
      btn.addEventListener("click", () => {{
        buttons.forEach((b) => b.classList.remove("selected"));
        btn.classList.add("selected");
        sessionStorage.setItem(key, btn.dataset.letter);
        applyTry(btn.dataset.letter);
        paintProgress(document.querySelector("[data-progress]"));
      }});
    }});
  }}

  function initUnlock() {{
    const panel = document.querySelector("[data-unlock]");
    if (!panel) return;
    const room = panel.dataset.room;
    const expected = panel.dataset.unlockHash;
    const ids = JSON.parse(panel.dataset.challengeIds || "[]");
    const roomCode = panel.dataset.roomCode || "";
    const nextHref = panel.dataset.nextHref || "";
    const msg = panel.querySelector(".msg");
    const codeEl = panel.querySelector(".room-code");
    const btn = panel.querySelector("[data-unlock-btn]");
    const continueWrap = panel.querySelector(".continue-wrap");
    const celebrate = document.querySelector("[data-celebrate]");
    const sceneBg = document.querySelector(".scene-bg");

    function showCelebrate(on) {{
      const vid = celebrate && celebrate.querySelector("video");
      const img = celebrate && celebrate.querySelector("img");
      if (on) {{
        if (vid && celebrate) {{
          const poster = vid.getAttribute("poster");
          if (sceneBg && poster) {{
            sceneBg.style.backgroundImage = `url("${{poster}}")`;
          }}
          const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
          if (reduce) {{
            celebrate.setAttribute("hidden", "");
            vid.pause();
            vid.currentTime = 0;
          }} else {{
            celebrate.removeAttribute("hidden");
            vid.currentTime = 0;
            vid.play().catch(() => {{
              celebrate.setAttribute("hidden", "");
            }});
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

    function applySuccess() {{
      panel.classList.remove("fail");
      panel.classList.add("success");
      if (msg) {{ msg.textContent = OK_MSG; msg.className = "msg ok"; }}
      if (codeEl) codeEl.textContent = roomCode;
      if (continueWrap && nextHref) {{
        continueWrap.innerHTML = `<a class="btn success" href="${{nextHref}}">Continue</a>`;
      }}
      showCelebrate(true);
    }}

    if (sessionStorage.getItem(unlockedKey(room)) === "1") {{
      applySuccess();
    }}

    btn?.addEventListener("click", async () => {{
      const trail = ids.map((id) => sessionStorage.getItem(storageKey(room, id)) || "").join("");
      if (ids.some((id) => !sessionStorage.getItem(storageKey(room, id)))) {{
        panel.classList.remove("success");
        panel.classList.add("fail");
        showCelebrate(false);
        if (msg) {{ msg.textContent = "Answer every challenge first."; msg.className = "msg bad"; }}
        setTimeout(() => panel.classList.remove("fail"), 450);
        return;
      }}
      const digest = await sha256Hex(trail);
      if (digest === expected) {{
        sessionStorage.setItem(unlockedKey(room), "1");
        applySuccess();
        burstConfetti();
      }} else {{
        panel.classList.remove("success");
        panel.classList.add("fail");
        showCelebrate(false);
        if (msg) {{ msg.textContent = FAIL_MSG; msg.className = "msg bad"; }}
        setTimeout(() => panel.classList.remove("fail"), 450);
      }}
    }});
  }}

  function initFinal() {{
    const root = document.querySelector("[data-final]");
    if (!root) return;
    const rooms = JSON.parse(root.dataset.rooms || "[]");
    const allOk = rooms.every((n) => sessionStorage.getItem(unlockedKey(n)) === "1");
    const gate = root.querySelector("[data-final-gate]");
    const win = root.querySelector("[data-final-win]");
    if (allOk) {{
      root.classList.add("success");
      if (gate) gate.hidden = true;
      if (win) win.hidden = false;
      burstConfetti();
      const media = root.querySelector("[data-final-media]");
      const sceneBg = root.querySelector(".scene-bg");
      const vid = media && media.querySelector("video");
      const img = media && media.querySelector("img");
      if (vid && media) {{
        const poster = vid.getAttribute("poster");
        if (sceneBg && poster) {{
          sceneBg.style.backgroundImage = `url("${{poster}}")`;
        }}
        const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        if (reduce) {{
          media.setAttribute("hidden", "");
          vid.pause();
          vid.currentTime = 0;
        }} else {{
          media.removeAttribute("hidden");
          vid.currentTime = 0;
          vid.play().catch(() => {{
            media.setAttribute("hidden", "");
          }});
        }}
      }} else if (sceneBg && img) {{
        sceneBg.style.backgroundImage = `url("${{img.getAttribute("src")}}")`;
      }} else if (media) {{
        media.removeAttribute("hidden");
      }}
    }} else if (gate) {{
      gate.hidden = false;
      if (win) win.hidden = true;
    }}
  }}

  document.querySelectorAll(".card").forEach((c) => c.classList.add("enter"));
  paintProgress(document.querySelector("[data-progress]"));
  initChoices();
  initUnlock();
  initFinal();
}})();
"""


def _layout(title: str, body: str, *, root_prefix: str = ".", body_class: str = "") -> str:
    cls = f' class="{_esc(body_class)}"' if body_class else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{_esc(title)}</title>
  <link rel="stylesheet" href="{root_prefix}/assets/styles.css">
</head>
<body{cls}>
{body}
<script src="{root_prefix}/assets/room.js"></script>
</body>
</html>
"""


def _progress_html(room: dict, current_id: str, root_prefix: str) -> str:
    ids = [ch["id"] for ch in room["challenges"]]
    dots = "".join('<span class="dot"></span>' for _ in ids)
    color = COLORS[room["color"]]
    return f"""
<div class="room-banner" style="background:#{color}">
  <div class="badge">Room {room['number']}</div>
  <h2>{_esc(room['icon'])} {_esc(room['name'])}</h2>
  <p class="muted" style="color:rgba(255,255,255,0.85);margin:0.35rem 0 0">{_esc(room['standard_label'])}</p>
  <div class="progress" data-progress data-room="{room['number']}"
       data-challenge-ids='{json.dumps(ids)}' data-current="{_esc(current_id)}">{dots}</div>
</div>
"""


def _nav(back: str | None, nxt: str | None, next_label: str = "Next") -> str:
    back_html = f'<a class="btn" href="{back}">Back</a>' if back else "<span></span>"
    next_html = f'<a class="btn accent" href="{nxt}">{_esc(next_label)}</a>' if nxt else "<span></span>"
    return f'<div class="nav">{back_html}{next_html}</div>'


def build_index(site_root: Path) -> None:
    steps = "".join(f"<li>{_esc(line)}</li>" for line in SITE_HOW_TO_LINES)
    tagline = PRODUCT.tagline.strip()
    cta = "Enter Room 1"
    if _is_scene_overlay():
        bg = ""
        paths = paths_for_root(PRODUCT_ROOT)
        hero_wide = paths["accepted"] / "hero_wide.png"
        if hero_wide.is_file():
            bg = "assets/hero_wide.png"
        elif paths["accepted_hero"].is_file():
            bg = "assets/hero_square.png"
        elif accepted_room(PRODUCT_ROOT, 1).is_file():
            bg = "assets/rooms/room1.png"
        else:
            first_id = ROOMS[0]["challenges"][0]["id"]
            if accepted_scene_still(PRODUCT_ROOT, first_id).is_file():
                bg = f"assets/scenes/{first_id}.png"
        pane = f"""
  <div class="badge">{_esc(PRODUCT.emoji_prefix)} Escape Room</div>
  <h1>{_esc(PRODUCT.title)}</h1>
  <p><strong>{_esc(PRODUCT.subtitle)}</strong></p>
  <p>{_esc(tagline)}</p>
  <p>{_esc(mission_blurb(len(ROOMS)))}</p>
  <p class="muted">{_esc(site_how_to_time(len(ROOMS)))}</p>
  <h2>How to play</h2>
  <ol class="how-to">{steps}</ol>
  <p>{_esc(PRODUCT.theme_icons)}</p>
  <div class="nav"><span></span><a class="btn accent" href="room1/index.html">{_esc(cta)}</a></div>
"""
        body = _overlay_shell(bg, pane)
        (site_root / "index.html").write_text(
            _layout(PRODUCT.subtitle, body, body_class="scene-overlay"),
            encoding="utf-8",
        )
        return
    body = f"""
<header class="hero">
  <div class="badge">{_esc(PRODUCT.emoji_prefix)} Escape Room</div>
  <h1>{_esc(PRODUCT.title)}</h1>
  <p><strong>{_esc(PRODUCT.subtitle)}</strong></p>
  <p class="tagline">{_esc(tagline)}</p>
  <p>{_esc(PRODUCT.theme_icons)}</p>
</header>
<main class="wrap">
  <div class="card">
    <p>{_esc(mission_blurb(len(ROOMS)))}</p>
    <p class="muted">{_esc(site_how_to_time(len(ROOMS)))}</p>
  </div>
  <div class="card">
    <h2>How to play</h2>
    <ol class="how-to">{steps}</ol>
  </div>
  <div class="card">
    <a class="btn accent" href="room1/index.html">{_esc(cta)}</a>
  </div>
</main>
"""
    (site_root / "index.html").write_text(_layout(PRODUCT.subtitle, body), encoding="utf-8")


def build_room_pages(site_root: Path) -> None:
    for idx, room in enumerate(ROOMS):
        room_dir = site_root / f"room{room['number']}"
        room_dir.mkdir(parents=True, exist_ok=True)
        challenges = room["challenges"]
        n = room["number"]

        # Intro
        first_ch = challenges[0]["id"]
        back_href = "../index.html" if n == 1 else f"../room{n-1}/unlock.html"
        if _is_scene_overlay():
            bg = ""
            if accepted_room(PRODUCT_ROOT, n).is_file():
                bg = f"../assets/rooms/room{n}.png"
            elif accepted_scene_still(PRODUCT_ROOT, first_ch).is_file():
                bg = f"../assets/scenes/{first_ch}.png"
            pane = f"""
  {_progress_html(room, "", "..")}
  <p>{_esc(room['intro'])}</p>
  <p><strong>{len(challenges)} challenges</strong> — answer them all, then unlock.</p>
  {_nav(back_href, f"challenge-{first_ch}.html", "Start Challenge 1")}
"""
            intro_body = _overlay_shell(bg, pane)
            (room_dir / "index.html").write_text(
                _layout(
                    f"Room {n}: {room['name']}",
                    intro_body,
                    root_prefix="..",
                    body_class="scene-overlay",
                ),
                encoding="utf-8",
            )
        else:
            scene = ""
            if accepted_room(PRODUCT_ROOT, n).is_file():
                scene = (
                    f'<figure class="room-scene">'
                    f'<img src="../assets/rooms/room{n}.png" alt="" width="1024" height="576" loading="eager">'
                    f"</figure>"
                )
            intro_body = f"""
<main class="wrap">
  {_progress_html(room, "", "..")}
  {scene}
  <div class="card">
    <p>{_esc(room['intro'])}</p>
    <p><strong>{len(challenges)} challenges</strong> — answer them all, then unlock.</p>
  </div>
  {_nav(back_href, f"challenge-{first_ch}.html", "Start Challenge 1")}
</main>
"""
            (room_dir / "index.html").write_text(
                _layout(f"Room {n}: {room['name']}", intro_body, root_prefix=".."),
                encoding="utf-8",
            )

        for i, ch in enumerate(challenges):
            prev_href = "index.html" if i == 0 else f"challenge-{challenges[i-1]['id']}.html"
            if i + 1 < len(challenges):
                next_href = f"challenge-{challenges[i+1]['id']}.html"
                next_label = f"Challenge {i+2}"
            else:
                next_href = "unlock.html"
                next_label = "Room unlock"
            choices = "".join(
                f'<button type="button" class="choice" data-letter="{letter}">'
                f"{_esc(choice)}</button>"
                for letter, choice in zip("ABCD", ch["choices"])
            )
            # Strip leading "A) " style if present — keep full choice text as stored
            if _is_scene_overlay():
                scene_url = f"../assets/scenes/{ch['id']}.png"
                tries = _tries_list(ch)
                bg_attr = f' style="background-image:url(\'{scene_url}\')"'
                caption_markup = ""
                if tries:
                    inner, payload = _caption_html(tries)
                    bg_attr += f' data-tries="{payload}"'
                    caption_markup = inner
                body = f"""
<div class="scene-bg"{bg_attr}>{caption_markup}</div>
<aside class="scene-pane">
  {_progress_html(room, ch['id'], "..")}
  <p class="meta">{_esc(ch['standard'])} · {_esc(ch['crosscut'])}</p>
  <h2>Challenge {i+1} of {len(challenges)}</h2>
  <p>{_esc(ch['question'])}</p>
  <div class="choices" data-choices data-room="{n}" data-challenge-id="{_esc(ch['id'])}">
    {choices}
  </div>
  {_nav(prev_href, next_href, next_label)}
</aside>
"""
                page = _layout(
                    f"Challenge {ch['id']}",
                    body,
                    root_prefix="..",
                    body_class="scene-overlay",
                )
            else:
                body = f"""
<main class="wrap">
  {_progress_html(room, ch['id'], "..")}
  <div class="card">
    <p class="meta">{_esc(ch['standard'])} · {_esc(ch['crosscut'])}</p>
    <h2>Challenge {i+1} of {len(challenges)}</h2>
    <p>{_esc(ch['question'])}</p>
    <div class="choices" data-choices data-room="{n}" data-challenge-id="{_esc(ch['id'])}">
      {choices}
    </div>
  </div>
  {_nav(prev_href, next_href, next_label)}
</main>
"""
                page = _layout(f"Challenge {ch['id']}", body, root_prefix="..")
            (room_dir / f"challenge-{ch['id']}.html").write_text(
                page,
                encoding="utf-8",
            )

        ids = [c["id"] for c in challenges]
        digest = room_unlock_hash(room)
        if idx + 1 < len(ROOMS):
            next_href = f"../room{ROOMS[idx+1]['number']}/index.html"
        else:
            next_href = "../final.html"
        celebrate = _celebrate_html(room, "..")
        panel = f"""
  {_progress_html(room, "", "..")}
  <div class="lock-panel" data-unlock
       data-room="{n}"
       data-unlock-hash="{digest}"
       data-challenge-ids='{json.dumps(ids)}'
       data-room-code="{_esc(room['code'])}"
       data-next-href="{next_href}">
    <div class="lock-icon" aria-hidden="true">🔒</div>
    <h2>Room {n} unlock</h2>
    <p>{_esc(site_unlock_prompt(idx + 1 >= len(ROOMS)))}</p>
    <p class="msg" aria-live="polite"></p>
    <div class="room-code" aria-label="Room code"></div>
    <button type="button" class="btn accent" data-unlock-btn>Unlock</button>
    <div class="continue-wrap"></div>
  </div>
  {_nav(f"challenge-{challenges[-1]['id']}.html", None)}
"""
        if _is_scene_overlay():
            unlock_body = _overlay_shell(
                _locked_unlock_bg(room, ".."),
                panel,
                bg_inner=celebrate,
            )
            page = _layout(
                f"Unlock Room {n}",
                unlock_body,
                root_prefix="..",
                body_class="scene-overlay",
            )
        else:
            unlock_body = f"""
<main class="wrap">
  {_progress_html(room, "", "..")}
  <div class="card lock-panel" data-unlock
       data-room="{n}"
       data-unlock-hash="{digest}"
       data-challenge-ids='{json.dumps(ids)}'
       data-room-code="{_esc(room['code'])}"
       data-next-href="{next_href}">
    <div class="lock-icon" aria-hidden="true">🔒</div>
    <h2>Room {n} unlock</h2>
    <p>{_esc(site_unlock_prompt(idx + 1 >= len(ROOMS)))}</p>
    <p class="msg" aria-live="polite"></p>
    <div class="room-code" aria-label="Room code"></div>
    {celebrate}
    <button type="button" class="btn accent" data-unlock-btn>Unlock</button>
    <div class="continue-wrap"></div>
  </div>
  {_nav(f"challenge-{challenges[-1]['id']}.html", None)}
</main>
"""
            page = _layout(f"Unlock Room {n}", unlock_body, root_prefix="..")
        (room_dir / "unlock.html").write_text(page, encoding="utf-8")


def build_final(site_root: Path) -> None:
    room_nums = [r["number"] for r in ROOMS]
    final_scene = ""
    paths = paths_for_root(PRODUCT_ROOT)
    final_video = paths["accepted"].joinpath("final.mp4")
    if final_video.is_file():
        poster = (
            ' poster="assets/final.png"' if paths["accepted_final"].is_file() else ""
        )
        final_scene = (
            '<figure class="final-scene">'
            f'<video src="assets/final.mp4"{poster} muted playsinline autoplay '
            'preload="auto" aria-label="Escape celebration"></video>'
            "</figure>"
        )
    elif paths["accepted_final"].is_file():
        final_scene = (
            '<figure class="final-scene">'
            '<img src="assets/final.png" alt="" loading="eager">'
            "</figure>"
        )
    if _is_scene_overlay():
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
    body = f"""
<main class="wrap final-beat" data-final data-rooms='{json.dumps(room_nums)}'>
  <header class="hero">
    <h1>You escaped!</h1>
    <p>{_esc(PRODUCT.subtitle)}</p>
  </header>
  <div class="card" data-final-gate>
    <p>Finish unlocking every room first, then return here.</p>
    <a class="btn" href="room1/index.html">Back to Room 1</a>
  </div>
  <div class="card" data-final-win hidden>
    {final_scene}
    <h2>Master unlock</h2>
    <p class="room-code" style="opacity:1">{_esc(PRODUCT.master_code)}</p>
    <p class="muted">Great teamwork — your class cracked the lockdown.</p>
  </div>
</main>
"""
    (site_root / "final.html").write_text(_layout("Final unlock", body), encoding="utf-8")


def write_assets(site_root: Path) -> None:
    assets = site_root / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    (assets / "styles.css").write_text(_styles(), encoding="utf-8")
    (assets / "room.js").write_text(_room_js(), encoding="utf-8")

    rooms_dir = assets / "rooms"
    rooms_dir.mkdir(parents=True, exist_ok=True)
    for room in ROOMS:
        n = room["number"]
        src = accepted_room(PRODUCT_ROOT, n)
        if src.is_file():
            shutil.copy2(src, rooms_dir / f"room{n}.png")
    paths = paths_for_root(PRODUCT_ROOT)
    cele = paths["accepted_celebration"]
    if cele.is_file():
        shutil.copy2(cele, assets / "celebration.png")
    if paths["accepted_hero"].is_file():
        shutil.copy2(paths["accepted_hero"], assets / "hero_square.png")
    hero_wide = paths["accepted"] / "hero_wide.png"
    if hero_wide.is_file():
        shutil.copy2(hero_wide, assets / "hero_wide.png")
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
    cele_video = paths["accepted"] / "celebration.mp4"
    if cele_video.is_file():
        shutil.copy2(cele_video, assets / "celebration.mp4")
    final_img = paths["accepted_final"]
    if final_img.is_file():
        shutil.copy2(final_img, assets / "final.png")
    final_video = paths["accepted"] / "final.mp4"
    if final_video.is_file():
        shutil.copy2(final_video, assets / "final.mp4")
    if _is_scene_overlay():
        scene_out = assets / "scenes"
        scene_out.mkdir(parents=True, exist_ok=True)
        for room in ROOMS:
            for ch in room["challenges"]:
                src = accepted_scene_still(PRODUCT_ROOT, ch["id"])
                if src.is_file():
                    shutil.copy2(src, scene_out / f"{ch['id']}.png")


def main() -> int:
    if PRODUCT.delivery_format != "google_site":
        print(
            f"Note: delivery_format is {PRODUCT.delivery_format!r}; "
            "building site pack anyway for preview."
        )
    site_root = PRODUCT.site_root()
    if site_root.exists():
        shutil.rmtree(site_root)
    site_root.mkdir(parents=True, exist_ok=True)
    write_assets(site_root)
    build_index(site_root)
    build_room_pages(site_root)
    build_final(site_root)
    print(f"Built Google Site pack → {site_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
