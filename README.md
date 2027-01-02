# Game & Product Design Skills (AI Kit Edition)

Design intelligence for AI coding agents that covers what happens **after** the layout looks fine: why players come back, how an economy stays balanced, how a game or app feels finished, how to map systems on one page, how to prompt realistic 3D scenes, and how to take a garment from a reference image to simulated cloth.

An extension of [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) by Next Level Builder (MIT), maintained by [AI Kit LLC](https://ai-kit.net).

![Before and after: default AI look versus polish rules applied](assets/before-after.png)

*Illustration by AI Kit. Left: common AI defaults (purple-blue glow, three competing buttons, emoji icons). Right: polish rules applied (one style, one hero accent, one primary button with weight, real type, empty space).*

## What's inside

| Domain | Entries | What it answers | Inspired by |
|---|---:|---|---|
| [`tactics`](skills/game-product-design/docs/product-game-tactics.md) | 20 | Which engagement and retention tactics fit, and where the ethical line is | Jacob Rodri (@jacobrodri_) |
| [`psychology`](skills/game-product-design/docs/product-psychology-principles.md) | 20 | Which psychology principles make a product easier to choose and finish | Abdrazak (@Abdraza33602160) |
| [`economy`](skills/game-product-design/docs/game-economy-mechanics.md) | 10 | How sinks, faucets, pricing and inflation stay in balance | @Jessica74087045 |
| [`polish`](skills/game-product-design/docs/game-polish-feel.md) | 12 | How to remove the cheap AI look and add game feel | @leolee_log |
| [`maps`](skills/game-product-design/docs/game-design-maps.md) | 19 | How to map systems, progression, loops and resources on one page | @1DavidNorman |
| [`3d`](skills/game-product-design/docs/3d-studio-prompting.md) | 12 | How to prompt realistic 3D scenes and critique CG giveaways | @0xMovez |
| [`garment`](skills/game-product-design/docs/garment-cloth-pipeline.md) | 18 | How to go from a garment reference to fitted, simulated and cached cloth on a character | @Jackmudr, @bachxth, NeDO projects |

Every row keeps the source framing and adds AI Kit's synthesis: product application, UI/UX hints, how to build, common mistake and ethical guardrail. Full credits are in [NOTICE.md](NOTICE.md).

## Install

```bash
npx skills add AIKitLLC/game-product-design-skills
```

Or copy the master prompt into your system prompt or custom instructions, with no install:

- [MASTER-PROMPT.txt](MASTER-PROMPT.txt)

## Guides

Step-by-step pages, each with prompts you can paste into your coding agent:

- [Why AI-built games look cheap, and 12 prompts to fix it](https://aikitllc.github.io/game-product-design-skills/ai-game-looks-cheap-fix/) (polish)
- [How to balance a game economy with an AI coding agent](https://aikitllc.github.io/game-product-design-skills/balance-game-economy-ai-agent/) (economy)
- [How to map your game on one page with an AI coding agent](https://aikitllc.github.io/game-product-design-skills/one-page-game-design-ai-agent/) (maps)
- [How to add game mechanics to a product (SaaS/app) with an AI coding agent](https://aikitllc.github.io/game-product-design-skills/gamify-product-ai-agent/) (tactics)
- [How to prompt realistic 3D game assets with an AI coding agent](https://aikitllc.github.io/game-product-design-skills/realistic-3d-game-assets-ai-agent/) (3d)
- [Product psychology principles for AI-built apps: a checklist for your coding agent](https://aikitllc.github.io/game-product-design-skills/product-psychology-ai-agent/) (psychology)

## Search

```bash
python3 skills/game-product-design/scripts/search.py --list-domains
python3 skills/game-product-design/scripts/search.py "daily streak reward" --domain tactics -n 3
python3 skills/game-product-design/scripts/search.py "currency inflation" --domain economy
python3 skills/game-product-design/scripts/search.py "looks cheap" --domain polish --full
python3 skills/game-product-design/scripts/search.py "progression map" --domain maps --json
python3 skills/game-product-design/scripts/search.py "cloth simulation fabric" --domain garment
```

Python 3 standard library only. If `--domain` is omitted, the best-matching domain is detected.

## Taxonomy

Seven domains across three categories and the master prompt's workflow stages. See [docs/SKILL-TAXONOMY.md](docs/SKILL-TAXONOMY.md).

## Use it with UI UX Pro Max

```bash
npx skills add nextlevelbuilder/ui-ux-pro-max-skill
```

UI UX Pro Max covers styles, palettes, font pairings, UX guidelines, charts, icons and 23 stacks. This edition adds the game and product design domains above. The same domains are also developed in the extended fork [AIKitLLC/ui-ux-pro-max-skill](https://github.com/AIKitLLC/ui-ux-pro-max-skill).

## Ethics

Every catalog carries ethical guardrails: no fake scarcity or countdowns, no hidden odds, no fabricated proof, no silent devaluation of earned balances, and no pressure aimed at minors.

## License

MIT. See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md). Upstream copyright (c) 2024 Next Level Builder.
