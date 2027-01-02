---
name: game-product-design
description: "Game and product design intelligence for AI coding agents: 20 product and game tactics, 20 product psychology principles, 10 game economy mechanics, 12 polish and game-feel tricks, 19 one-page game design maps, a 12-entry realistic 3D studio prompting roadmap, and a 18-entry garment and cloth simulation pipeline, plus one copy-paste master prompt. Use when designing or reviewing game loops, retention, progression, economies, credits or pricing, onboarding, rewards, game feel, UI polish, realistic 3D scenes, or garment and cloth simulation for characters. AI Kit Edition, extending UI UX Pro Max by Next Level Builder (MIT)."
license: MIT
metadata:
  author: AI Kit LLC
  edition: AI Kit Edition
  upstream: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
---

# Game & Product Design Skills (AI Kit Edition)

Searchable design guidance for games and products, built as an extension of [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill). It covers the parts a UI skill usually skips: why players come back, how an economy stays balanced, how a game feels finished, how to map systems on one page, and how to prompt realistic 3D scenes.

## Catalogs

| Domain | Entries | Use it for |
|---|---:|---|
| `tactics` | 20 | Retention and engagement tactics from mobile games, with product applications and ethical guardrails |
| `psychology` | 20 | Psychology principles from successful products, applied to products and games |
| `economy` | 10 | Gold sinks, faucets, pricing, durability, restocking, inflation, endgame economy |
| `polish` | 12 | Removing the cheap AI look: one style, real fonts, weight, sound, shadows, rewards |
| `maps` | 19 | One-page maps of systems, progression, loops, resources and interactions |
| `3d` | 12 | Realistic 3D studio prompting: engine choice, render-look-fix loop, camera, scale, lighting |
| `garment` | 18 | Garment reference to simulated cloth: patterns, character fitting, fabric, NeDO cloth solve, checks, cache export |

## How to use

1. Read `MASTER-PROMPT.txt` in this folder for the 8-step workflow, domain rules, ethical guardrails and QA checklist.
2. Search the catalog that matches the task before designing:

```bash
python3 scripts/search.py --list-domains
python3 scripts/search.py "daily streak reward" --domain tactics -n 3
python3 scripts/search.py "currency inflation" --domain economy
python3 scripts/search.py "looks cheap purple gradient" --domain polish
python3 scripts/search.py "progression" --domain maps --json
python3 scripts/search.py "cloth penetration on character" --domain garment
```

If the skill is installed elsewhere, resolve `scripts/search.py` relative to this `SKILL.md`. Python 3 standard library only.

3. Apply the ethical guardrail on every matched row. No fake scarcity, hidden odds, fabricated proof, or pressure aimed at minors.
4. For styles, palettes, fonts, UX guidelines and stack rules, use the upstream UI UX Pro Max skill alongside this one.

## Sources and credits

Each catalog credits the public post that inspired it: Jacob Rodri (@jacobrodri_, tactics), Abdrazak (@Abdraza33602160, psychology), @Jessica74087045 (economy), @leolee_log (polish), @1DavidNorman (maps, method by Stone Librande) and @0xMovez (3D). The garment catalog credits @Jackmudr, @bachxth and the open-source NeDO projects. Rows separate the source framing from AI Kit's added synthesis. See the repository NOTICE.md.
