# Skill Taxonomy — Game & Product Design Skills (AI Kit Edition)

The catalogs are organized in three levels so an agent can pick the right one before searching.

## Levels

- **Level 0 — Workflow stage**: where in the 8-step master prompt workflow the catalog helps.
- **Level 1 — Category**: `product-strategy`, `game-design`, `motion-3d`.
- **Level 2 — Domain**: the seven searchable catalogs in this skill.

## Map

| Level 0 stage | Level 1 category | Level 2 domain | Entries | Level 3 entry groups |
|---|---|---|---:|---|
| Stage 1 · Strategy and system map | `game-design` | `maps` | 19 | System index, one-pagers, progression, loops, routes, resources, interaction matrices, thresholds |
| Stage 4 · Behavior | `product-strategy` | `tactics` | 20 | Rewards, streaks, scarcity timing, retries, combos, choice, social comparison, guilt |
| Stage 4 · Behavior | `product-strategy` | `psychology` | 20 | Choice load, loss and ownership, progress, pricing presentation, proof, defaults |
| Stage 4 · Behavior | `game-design` | `economy` | 10 | Sinks, faucets, pricing, scarcity, durability, crafting, restocking, inflation, risk, endgame |
| Stage 5 · Motion, 3D and polish | `game-design` | `polish` | 12 | Style consistency, color, type, space, depth, sound, reward animation, onboarding, scope, playtesting |
| Stage 5 · Motion, 3D and polish | `motion-3d` | `3d` | 12 | Studio setup, engine choice, render-look-fix loop, briefs, Blender, asset desk, Unreal, C++ renderer, packaging |
| Stage 5 · Motion, 3D and polish | `motion-3d` | `garment` | 18 | Reference analysis, patterns and mesh, character fitting, fabric materials and physics, cloth solve, preview and preflight, agent API, cache export, proof, delivery |

## Browse

```bash
python3 skills/game-product-design/scripts/search.py --list-domains
python3 skills/game-product-design/scripts/search.py --domain economy --list
```

Machine-readable version: [`skills/game-product-design/data/taxonomy.json`](../skills/game-product-design/data/taxonomy.json).

Styles, palettes, typography, UX guidelines, charts, icons and the 23 technology stacks belong to the upstream [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) skill.
