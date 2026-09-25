# Content-Aware TPT Product Images

**Date:** 2026-07-09  
**Status:** Draft, awaiting user review  
**Scope:** Template at `~/tpt_product/` (scaffolds inherit); hero MVP first, room scenes later

## Problem

`build_thumbnails.py` produces TPT listing images with Pillow color blocks, gradients, and typography only. Covers do not show students investigating, room themes, or real challenge content. Listing thumbnails look generic and under-sell the escape-room experience compared to top TPT products that show kids + activity content at a glance.

## Goals

1. Generate **flat educational** scene art of students solving/investigating, themed to the product (title, tagline, room blurbs).
2. **Hybrid composite:** Pillow overlays real product text (title, grade, PE strip, optional challenge peek) so storefront images show actual content — never rely on AI-rendered text for readability.
3. Fit the existing chain: scaffold → build → QA, with a new image step that is optional when no API key is present.
4. **Review gate:** generated scenes land in staging; accepted assets only after explicit approve.
5. **Cache** by prompt hash so rebuilds are deterministic and cheap.
6. Ship a **hero MVP** (~3 listing outputs from 1–2 base scenes) that can expand to per-room scenes later without rewriting the architecture.

## Non-Goals (MVP)

- Per-challenge scene generation (~19 images).
- Photo-real or storybook styles as the default (may be added later as style presets).
- In-slide/PDF room art in the first cut (architecture must not block it; implementation deferred).
- Committing API keys or provider secrets to the repo.
- Replacing color-block thumbnails as the only path — fallback must remain.

## Decisions (from brainstorm)

| Decision | Choice |
|---|---|
| Surfaces | Full pipeline eventually; **hero listing set first** |
| Visual style | **Flat educational scenes + hybrid content overlays** |
| Generation | **Automated API in build**, with cache (not regenerate every run) |
| Quality gate | **Review gate** (staging → `--accept-images`) |
| Image count (MVP) | **Hero only** (square + wide + small derived) |
| Implementation shape | New **`build_images.py`** step; enhance `build_thumbnails.py` for composite |

## Architecture

```
product_spec.yaml + escape_room_content.py
        │
        ▼
image_prompts.py          # style preamble + product scene prompt (no I/O)
        │
        ▼
build_images.py
  • call image API when key present
  • write assets/generated/staging/
  • --accept-images → assets/generated/accepted/
  • cache key = hash(style_id + prompt + size)
  • --regen-images forces new generation for that key
        │
        ▼
build_thumbnails.py
  • if accepted hero exists → use as background
  • else → existing color-block art
  • always Pillow-composite title / grade / PE / optional challenge peek
        │
        ▼
qa_check.py --post-build
  • when images.enabled: require accepted hero + three output PNGs
```

### Updated build chain (when images enabled)

```bash
python3 build_images.py
# human reviews assets/generated/staging/hero_square.png
python3 build_images.py --accept-images
python3 build_slides.py && python3 build_pdfs.py \
  && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

Do **not** auto-chain generate + accept in one command for normal use — the review gate is intentional.  
`--accept-images` must not call the API. CI may use fixtures under `accepted/` and skip generation.

## Components

### 1. `image_prompts.py`

- Exports `build_hero_prompt(product) -> str` (and later `build_room_prompt(product, room)`).
- Locked **style preamble**: flat educational vector illustration; diverse elementary/middle students; science-lab / escape-room investigation; no photorealism; **no students wearing headscarves, burkas, or hijabs**; **no text, letters, numbers, logos, or watermarks in the image**.
- Product body: short_title/subtitle, tagline (sanitized), theme_icons (as subject cues, not emoji dump), room `preview_name` / `blurb` / `domain_label`.
- **Must not** include answer keys, correct digits, or full challenge choice text that spoils answers. Challenge peek for overlays is selected in the thumbnail compositor from content, not painted by the model.

### 2. `build_images.py`

| Flag | Behavior |
|---|---|
| (default) | Generate missing cache entries into `staging/`; skip if cached staging/accepted exists for key |
| `--regen-images` | Ignore cache; regenerate into staging |
| `--accept-images` | Copy validated staging hero → `accepted/`; no API call |
| `--dry-run` | Print prompts and paths; no network |
| `--require-images` | Exit non-zero if generation fails (default: warn + allow fallback) |

**Provider:** pluggable client behind `generate_image(prompt, size) -> bytes`. MVP ships **one** concrete provider; pick during implementation from whatever credential is already available on the machine (OpenAI Images, Gemini, Flux, etc.). Swapping providers later must not change staging/accepted paths or prompt-builder APIs. Key via env (`TPT_IMAGE_API_KEY` and/or provider-specific vars documented in README). Never read keys from `product_spec.yaml`.

**Hero asset contract:**

- Generate `hero_square.png` (scene only, square, e.g. 1024×1024 or 1536×1536 depending on provider).
- Wide preview and small thumb are **derived** in `build_thumbnails.py` (crop/letterbox + resize), not separate API calls in MVP — unless quality requires a second wide prompt later.

### 3. Enhanced `build_thumbnails.py`

- Load `assets/generated/accepted/hero_square.png` when present.
- Composite layers: dark gradient scrim for text contrast → title → subtitle/grade → PE strip → optional Room 1 Challenge 1 card peek (question stem + A–D labels **without** revealing which digit is correct beyond normal product preview norms; prefer stem + choice letters only, or a non-spoiling excerpt).
- If no accepted hero: keep current color-block behavior unchanged.
- Output filenames still from `PRODUCT.output_files` (square / preview / small).

### 4. Spec + product facade

Optional block in `product_spec.yaml`:

```yaml
images:
  enabled: true
  style: flat_educational_hybrid
  provider: openai   # or whatever MVP implements
  hero_prompt_extra: ""   # optional one-line override/addition
```

`product.py` exposes these fields with safe defaults (`enabled: false`) so existing products need no edit.

### 5. Scaffold / skills / MEMORY

- Document the image step in `tpt-escape-room-template` skill and `MEMORY.md` build chain.
- `scaffold_new_product.py` copies empty `assets/generated/.gitkeep` structure (or creates dirs on first `build_images.py`).
- `.gitignore`: ignore `assets/generated/staging/` and optionally large binaries under `accepted/` **or** allow committing accepted heroes for reproducibility — **default: commit accepted heroes** so clones build thumbnails without an API key; ignore staging only.

## Directory layout

```
assets/generated/
  staging/
    hero_square.png
    meta.json          # prompt, hash, provider, timestamp
  accepted/
    hero_square.png
    meta.json
  cache/
    <hash>.png         # optional raw cache before staging copy
```

## Error handling & fallbacks

| Condition | Behavior |
|---|---|
| `images.enabled: false` or missing | Skip `build_images`; color-block thumbnails |
| No API key | Warn; skip generation; use accepted if present else color-block |
| API failure / timeout | Keep prior accepted; else color-block; non-zero only with `--require-images` |
| Staging present, not accepted | Thumbnails do **not** use staging as background when review gate is on; warn |
| Invalid image (size/corrupt) | Reject accept; leave staging for `--regen-images` |

## Testing

1. **Prompt unit tests:** hero prompt contains title/theme/room labels; excludes room `code` and challenge `digits` values.
2. **Cache key:** stable for identical inputs; changes when tagline or `hero_prompt_extra` changes.
3. **Accept path:** copies staging → accepted; does not call provider.
4. **Mocked provider integration:** fixture PNG through composite produces three output files under a temp `output_dir`.
5. **QA:** when `images.enabled`, post-build fails if accepted hero missing; passes with fixtures.

## Future extensions (out of MVP, architecture-ready)

- Per-room scenes for slides/PDFs (`build_room_prompt`, `accepted/room{n}.png`).
- Shared branded base scenes in template + subject accent generation (Approach 3 hybrid).
- Style presets: `storybook`, `photo_real` behind `images.style`.
- Agent-assisted review UI (open staging in browser) — optional, not required for MVP.

## Success criteria

- With key + accept: listing PNGs show flat educational student investigation scenes **and** sharp product typography/PE/challenge peek.
- Without key: existing color-block path still passes QA for products with `images.enabled: false`.
- Regenerating the same product without `--regen-images` does not call the API when cache/accepted exists.
- No secrets in git; no AI-generated title text as the sole title rendering.
