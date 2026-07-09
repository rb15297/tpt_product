# Agentic stack integration (Kun Chen + Cursor)

This template uses **Cursor** as the day-to-day agent. Kun Chen’s open-source
tools plug in at the edges: visual planning, gated template pushes, and (later)
parallel/overnight work.

## Map

| Phase | Tool | When |
|---|---|---|
| Plan | Cursor + `tpt-product-studio` + **lavish-axi** | Every new SKU |
| Build product | Cursor + `tpt-escape-room-template` | Every product |
| Validate template | `scripts/template_gate.sh` | Before push / in CI |
| Ship template PRs | **no-mistakes** (optional) | When `origin` exists |
| Parallel template work | **treehouse** (optional) | Multi-branch refactors |
| Overnight batches | **gnhf** (optional, later) | Research drafts |
| Crew orchestration | **firstmate** (optional, later) | Multi-agent; Cursor is enough now |

**Do not** run no-mistakes / treehouse / firstmate on every `tpt_productN` content
tweak. Those folders are product snapshots; the **template** is the software repo.

## Lavish (Phase 1) — install & use

Zero install required for agents:

```bash
npx -y lavish-axi docs/plans/<slug>-plan.html
npx -y lavish-axi poll docs/plans/<slug>-plan.html
```

Optional skill install (project-local):

```bash
cd ~/tpt_product
npx skills add kunchenguid/lavish-axi --skill lavish
```

Workflow is encoded in `.cursor/skills/tpt-product-studio` Stage 1.5.

## Template gate (Phase 2) — always available

```bash
cd ~/tpt_product
./scripts/template_gate.sh
```

Runs `pytest` then `qa_check.py`. Cursor agents should run this before claiming
template work is done. Product folders still use:

```bash
python3 qa_check.py --post-build
```

after builds.

## no-mistakes (Phase 2) — after GitHub remote exists

Prerequisites: `no-mistakes` binary, a supported agent CLI, and `gh` (or other
host CLI) authenticated. Install:

```bash
curl -fsSL https://raw.githubusercontent.com/kunchenguid/no-mistakes/main/docs/install.sh | sh
no-mistakes doctor
```

In this repo (once `origin` points at GitHub):

```bash
cd ~/tpt_product
no-mistakes init
```

Configure the gate’s test/lint steps to invoke **this repo’s** script (exact
config keys vary by no-mistakes version — prefer pointing test/lint at):

```bash
./scripts/template_gate.sh
```

Push through the gate instead of `origin`:

```bash
git push no-mistakes <branch>
```

Or from an agent: `/no-mistakes` after `no-mistakes init` installed the skill.

## treehouse / firstmate / gnhf (Phase 3 — later)

- **treehouse** — `treehouse` from `~/tpt_product` when running parallel template
  refactors so worktrees do not collide.
- **firstmate** — only if you outgrow Cursor’s built-in subagents for multi-PR
  template work.
- **gnhf** — overnight “research 3 niches → write Lavish drafts” loops.

## AXI

Treat [axi](https://github.com/kunchenguid/axi) as a design standard: if we add a
`tpt` CLI wrapper, make it agent-ergonomic (TOON, concise, discoverable) rather
than dumping large JSON via MCP.
