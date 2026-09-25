# Google Site delivery format

**Date:** 2026-07-18  
**Status:** Approved for implementation  
**Repo:** `~/tpt_product` (canonical template)

## Problem

Sellers want a click-and-assign digital escape room (marketed as Google Site delivery) instead of PPTX → Google Slides. New Google Sites has no create/publish API. Buyers should open a seller-hosted URL only (no redistributable HTML in the TPT zip).

## Decisions

| Decision | Choice |
|---|---|
| Format switch | `delivery_format: pptx \| google_site` in `product_spec.yaml` |
| Buyer delivery | Seller-hosted `google_site_url` only (GitHub Pages) |
| PPTX when Sites | Skip `build_slides.py` |
| Scene images | Cursor Grok (`images.enabled`, `provider: cursor_grok`) — mandatory for Sites SKUs |
| Hosting | Public `rb15297/<kebab-slug>` GitHub Pages (student site only, `.nojekyll`) |
| Unlock pedagogy | Teacher-free; SHA-256 of letter trail vs build-time hash |
| Anti-cheat | Soft / classroom-trust (client-side OK) |
| Secrets in student site | Never cleartext `answer`, `digits` maps, or `explanation` |
| Digit maps | Remain in Teacher Guide PDF only |

## Architecture

```
product_spec.yaml + escape_room_content.py
        → product.py (PRODUCT)
        → GenerateImage (cursor_grok) → assets/generated/accepted/
        → build_sites.py  (when google_site)  → output/{site_dir}/
        → build_slides.py (when pptx)         → *.pptx
        → build_pdfs.py / build_thumbnails.py → PDFs + PNGs
        → qa_check.py --post-build (format-aware)
        → GitHub Pages deploy → set google_site_url → rebuild PDFs
```

**Default host (Unit 1+ pattern):** publish `output/{site_dir}/` to public GitHub Pages under
`rb15297/<kebab-slug>/` with `.nojekyll` (student HTML only — no teacher PDFs). Set
`google_site_url` to `https://rb15297.github.io/<slug>/`, rebuild PDFs so the teacher guide
carries the live link. Reference: rainforest-sensor-lockdown, energy-circuit-breakout,
collision-energy-crisis. Full agent recipe: `.cursor/skills/tpt-escape-room-template`.

## Self-paced unlock

1. Challenge pages save A–D choices in `sessionStorage` (`room{N}.ch{id}`).
2. Room `unlock.html` hashes the letter trail with Web Crypto SHA-256 and compares to `data-unlock-hash` (build-time digest of correct letters).
3. Success → reveal thematic room `code`, continue to next room / final.
4. Failure → no per-item spoilers; student may revise answers.
5. Final page requires each room unlocked (session flags) before master unlock + credits.

Build-time: `SHA256("".join(ch["answer"] for ch in room["challenges"]))`.

## Site pages

- `index.html` — title + self-paced how-to  
- `room{N}/index.html`, `challenge-*.html`, `unlock.html`  
- `final.html`  
- `assets/styles.css` (PRODUCT colors as CSS variables + engagement motion)  
- `assets/room.js` (storage, hash compare, motion class toggles)

## Scene images (Sites SKUs)

Accepted under `assets/generated/accepted/`; `build_sites.py` copies when present:

| Accepted file | Site placement |
|---|---|
| `room{N}.png` | `assets/rooms/room{N}.png` on room intro |
| `celebration.png` | unlock success |
| `final.png` | final win card |
| `hero_square.png` | TPT thumbnails (`build_thumbnails.py`) |

Spec: `images.enabled: true`, `style: flat_educational_hybrid`, `provider: cursor_grok`.

## Engagement (CSS-first)

Progress rail, choice select highlight, page enter fade, unlock fail shake, unlock success + short confetti, final stronger beat. Honor `prefers-reduced-motion`. No animation libraries, audio, or per-challenge correct/incorrect flashes.

## Spec contract

- `delivery_format` required  
- `google_site_url` required (non-`TODO:`) when `google_site`  
- Deck `output_files` keys required only for `pptx`  
- `site_dir` required only for `google_site` (default folder name `escape_room_site`)  
- Shared PDF/PNG `output_files` keys always required  

## QA

Post-build artifacts depend on format. Sites build also scanned so student HTML/JS does not contain digit-map values, cleartext answer letters as unlock secrets, or explanation text.

## Out of scope

Google Sites API publish, HTML in buyer zip, server-side grading, dual unlock modes in one SKU, heavy animation frameworks.
