# Agent Handoff — Warehouse Space Lockout (6.G.A)

**Series:** 6th Grade Math Escape Rooms (Maple Creek Lockdown)
**Build this SKU only.** Do not scaffold or build other series products.

Include **6.G.A.3** as one item in Room 2 (a polygon on the coordinate plane). The other three items in that room stay composite area.

Copy the Mall Lockout shape. Do not copy its food court and kiosk items.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and the series design spec:
   `~/tpt_product/docs/superpowers/specs/2026-10-04-6th-grade-math-escape-series-design.md`
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Warehouse Space Lockout |
| Subtitle | 6th Grade Area, Surface Area, and Volume Escape Room |
| Grade / Subject | 6th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `warehouse-space-lockout` |
| `seo.tpt_listing_title` | 6th Grade Area and Volume Digital Escape Room \| 6.G |
| Theme | Maple Creek shipping warehouse |
| Tagline | A rogue AI agent scrambled the warehouse locks during career day. Override each zone to reveal a code. The loading dock opens when the four codes are entered in order. |
| Suggested palette | Ink `#1A2F4A` / navy `#1E4D6B`, accent forest `#2F6B4F`, cream `#F4EFE4`, room5 `#1E4A34` |
| Theme icons | Floor · Grid · Net · Pack · LoadingDock |
| `hero_prompt_extra` | small town shipping warehouse navy forest floor grid crate net rectangular prism loading dock padlock kiosk screen garbled numbers |

Prop: one crate net and the floor grid it sits on. Do not add a second vault or rogue-agent character portrait.

One incident. The class is locked inside the warehouse during career day because a rogue AI agent scrambled four zone locks. Use after area, surface area, and volume. Spring. The listing title stays the SEO line above.

## Standards

**pe_strip (list):**

```yaml
pe_strip:
  - "6.G"
  - "6.G.A.1"
  - "6.G.A.2"
  - "6.G.A.3"
  - "6.G.A.4"
```

**standards_list:** `6.G.A.1`, `6.G.A.2`, `6.G.A.3`, `6.G.A.4`

Standards stay in the teacher PDF and `pe_strip`. They do not appear in hero copy or stems.

## Room outline (5 x 4 challenges)

| Room | Name | Beat | Job |
|---|---|---|---|
| 1 | Floor | Briefing | Area of a triangle by decomposing. Item 1 shows the rectangle already drawn around it. |
| 2 | Grid | Scale | A larger composite on the same grid, plus one polygon on the coordinate plane. |
| 3 | Net | Twist | The second view is the crate's faces. Match a net, then find surface area. |
| 4 | Pack | Trap | Volume with a fractional edge. Three choices drop the fraction or add the edges. |
| 5 | LoadingDock | Transmission | One crate: volume, then surface area of its net. Item 4 is the four room codes in order. |

Author these four challenges. Rooms 1-4 are one step. Only room 5 chains. Students pick the figure, net, or measure. They do not need a drawing tool.

1. Floor: (1) a rectangle of area 24 is already drawn, with a diagonal splitting it; what is the triangle's area? (2) a triangle decomposed from a different rectangle. (3) a parallelogram made from two matching triangles. (4) choose the decomposition that gives the area. Wrong choices use the whole rectangle, or add the side lengths.
2. Grid: (1) area of a small composite on the grid, with one rectangle already counted. (2) a larger composite of the same kind. (3) a second composite. (4) one polygon drawn on the coordinate plane; the student names the polygon or its area from the vertices (6.G.A.3). That is the only coordinate-plane item in this SKU.
3. Net: (1) which net folds into the rectangular prism on the floor? (2) reject a net that does not fold into that prism. (3) surface area from the matching net, with one face already counted. (4) surface area of a second prism. Wrong choices count a face twice or forget a pair of faces.
4. Pack: the stem asks for the volume. Three choices drop the fraction or add the edges. (1) edges 4, 3, and 1/2. (2) two fractional edges. (3) how many 1/2-unit cubes fill a prism whose volume was just implied by whole edges. (4) which prism holds a given volume. Wrong choices multiply only the whole edges, or add length + width + height.
5. LoadingDock, one crate: (1) which dimensions give a volume of 24? (2) check a second face pair on that same crate. (3) surface area of the whole net, using the dimensions from item 1. (4) the override key is the Floor, Grid, Net, and Pack codes in that order.

Item 3 uses the dimensions chosen in item 1. Keep the volume a whole number.

## Scene state

Same crate net and floor grid in every still. Locked still shows the rogue agent scrambled the prop. Repaired still shows the zone cleared.

| Room | Locked | Repaired |
|---|---|---|
| Floor | Grid lines broken across the triangle | Triangle outlined on a whole grid |
| Grid | Composite tiles scattered | Tiles joined into the figure |
| Net | Net folded wrong, a face hanging open | Net matched and closed around the prism |
| Pack | Crate packed past the fill line | Crate filled to the volume line |
| LoadingDock | Loading dock door shut on an empty net | Door open, net labeled, crate packed |

Celebration art is the open loading dock and the class boarding the bus. Not a generic cheer.

## Content rules

- Exactly 5 rooms and 4 challenges per room. A-D choices with **4 distinct digits**. Room `code` is the correct digit sequence, not the math answer.
- Rooms 1-4 are one step. Only room 5 is multi-step.
- Room 5 item 4 is not new math. Its correct choice text is the four room codes in order. Distractors reorder them or change one digit. The stem says to reopen the room that does not match.
- Stems are crate and grid problems. The trap room asks for the volume. It does not ask the student to name the mistake.
- A hard stem may include one station-note sentence. Do not add hint-card levels.
- `theme_icons` is `Floor · Grid · Net · Pack · LoadingDock`.
- Market as **one class period** (20 items).
- Define `colors.room5`. Do not leave the scaffold at four room colors.
- Sanitize fancy Unicode for fpdf2.
- Replace all scaffold `TODO` before QA.
- SEO tags: 6th grade area escape room, surface area, volume, nets, 6.G, digital escape room.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Warehouse Space Lockout" --grade "6th Grade" --subject "Math"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, and images (`cursor_grok`, `flat_educational_hybrid`).
Add `colors.room5`. Add per-room `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`, plus `scene_prompts.py`.
Accept `hero_wide.png`, `scenes/{id}.png`, `room1.png` through `room5.png`, and locked unlock stills before QA. Locked and repaired stills show the same prop. Do not ship the card layout.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/warehouse-space-lockout (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/warehouse-space-lockout/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
