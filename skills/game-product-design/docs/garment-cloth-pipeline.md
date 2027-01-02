# Garment & Cloth Simulation Pipeline

Search domain: `garment` | Level 1 category: `motion-3d`

This catalog holds 18 stages and practices for taking a garment from a reference image to a simulated, cached 3D garment animation with an AI coding agent: reference analysis, pattern and mesh generation, character fitting, fabric materials and physics settings, cloth solving, preview and preflight checks, agent interfaces, safe weight loading, hardware choice, cache export, proof of simulation, and delivery.

Sources:

- [@Jackmudr](https://x.com/Jackmudr/status/2139268655607332972), breakdown of a garment AI agent: six pipeline modules (visual analysis, garment modeling, character fitting, materials, physics solve, render output) and a staged prompt.
- [@bachxth (Ty Bach)](https://x.com/bachxth/status/2139145244860137520), the original demo: concept image in, flat patterns, drape, look development, then cloth solved per frame with NeDO.
- [zhojyu/nedo](https://github.com/zhojyu/nedo), Neural Deformable Optimizer by Jingyu Zhou, Chenyang Zhou, Junjie Cao, Miles Macklin and Anka He Chen (Dalian University of Technology and NVIDIA), Apache-2.0. [Project page](https://zhoujingyu.com/nedo/).
- [Ni-zav/nedo-blender](https://github.com/Ni-zav/nedo-blender), unofficial Blender add-on, GPL-3.0-or-later.
- [sanjiayi314/nedo-character-physics](https://github.com/sanjiayi314/nedo-character-physics), unofficial Blender extension for coupled soft-body and cloth, Apache-2.0.
- [LUKE-hyungjin/newton-blender](https://github.com/LUKE-hyungjin/newton-blender), unofficial Newton and NeDO Blender add-on (add-on GPL-3.0-or-later, other parts Apache-2.0).

## Source framing vs. synthesis

- **From the sources**: the pipeline stages, the tool capabilities and the rules described in the post and in each repository README.
- **Added synthesis (marked `Synthesis:`)**: how each stage applies to game characters, virtual try-on and agent pipelines, plus the verification checks.
- **Not reproduced**: the prompt text in the @Jackmudr post is not copied here. The agent brief below restates its requirements in AI Kit's own words.
- **Not verified by AI Kit**: speed claims in the posts (for example solve time on an RTX 5090) are the authors' own and are not repeated as catalog facts. Timings depend on hardware, mesh size and quality settings.
- **Licenses**: link to these projects and run them as separate tools. Do not copy GPL-3.0 add-on code into an MIT project. Keep upstream copyright and license notices when redistributing Apache-2.0 code.

Data file: `skills/game-product-design/data/garment-cloth-pipeline.csv`

Companion catalogs:

- [Realistic 3D Studio Prompting](3d-studio-prompting.md), searched with `--domain 3d`
- [Game Polish / Premium Feel](game-polish-feel.md), searched with `--domain polish`
- [Skill Taxonomy](../../../docs/SKILL-TAXONOMY.md)

## Search

```bash
python3 skills/game-product-design/scripts/search.py "cloth penetration multi-layer" --domain garment
python3 skills/game-product-design/scripts/search.py "fit garment to character collision proxy" --domain garment
python3 skills/game-product-design/scripts/search.py "bake alembic cache unreal" --domain garment --full
```

## Agent brief (AI Kit restatement)

Give the agent the four repositories above as references and ask it to act as a 3D technical artist who knows Blender, Unreal Engine, garment modeling and cloth simulation. Ask for a staged pipeline from reference image to garment animation, where each stage writes an output that can be checked and rerun on its own:

1. Read the reference image and write down silhouette, pattern pieces, seams and fabric.
2. Generate an editable garment mesh with Blender Python, including sewing, topology cleanup and UVs.
3. Fit the garment to the rigged character, with a closed collision proxy and pin points.
4. Set stretch, bend, friction, density and damping from the fabric type.
5. Solve the cloth with an existing open solver such as NeDO, checking body penetration, layer contact and stability in extreme poses.
6. Build PBR fabric materials that keep the reference weave, folds and sheen.
7. Preview at low resolution and short length before the full-quality solve.
8. Export the Blender project, garment mesh, textures and animation cache, and check the import in the target engine.
9. Reuse open-source implementations instead of writing a solver, run every stage for real, capture screenshots as proof, and never pass off preset animation as simulation.

## Entries

| No | Stage | Entry | Verification |
|---:|---|---|---|
| 1 | 01 Reference analysis | Read the Garment Reference | Compare the written spec against the reference side by side and get sign-off before any mesh is generated. |
| 2 | 02 Garment modeling | Generate Patterns, Seams and the Garment Mesh | Check that every seam pairs edges of matching length, the mesh has no loose or non-manifold edges, and UVs have no overlaps. |
| 3 | 03 Character fitting | Fit the Garment to the Animated Character | At the start frame, count garment vertices inside the body; the count should be zero or cleared before simulation. |
| 4 | 03 Character fitting | Classify Garment Parts and Bind Trims | Play the cached motion and check that trims and accessories stay attached and do not poke through the cloth. |
| 5 | 04 Fabric look | Build PBR Fabric Textures | Render a close-up under the final light setup and compare weave scale, sheen and fold shading with the reference. |
| 6 | 05 Physics solve | Set Fabric Physics Parameters | Drop or swing the garment on a simple test motion and compare drape and fold size with a real reference of that fabric. |
| 7 | 05 Physics solve | Solve Cloth with a Learned Optimizer (NeDO) | Run one of the upstream example scenes first and compare with its published result before using your own garment. |
| 8 | 05 Physics solve | Handle Multi-Layer Cloth and Body Contact | Audit sampled frames across the shot for cloth-cloth and cloth-body intersections and report the count; the target is zero. |
| 9 | 05 Physics solve | Simulate Soft Tissue with the Garment | Check that soft regions settle after motion stops and that tight clothing leaves a believable impression without jitter. |
| 10 | 05 Physics solve | Preview Low Resolution, Then Solve at Full Quality | Approve the preview for fit and collisions before spending time on the final solve. |
| 11 | 05 Physics solve | Run Preflight Checks and Fix Setup Errors | The preflight report shows no blocking errors before the solve starts. |
| 12 | Agent interface | Give Agents the Same Controls as the UI | Run the pipeline headless once and confirm each stage writes a report the next stage can read. |
| 13 | Agent interface | Isolate Heavy Solvers in a Worker Process | Confirm the host app still opens normally and the worker reports its device and version at startup. |
| 14 | Agent interface | Load Model Weights Safely and Verify Them | The checksum matches the published value and the conversion log shows no errors. |
| 15 | Agent interface | Pick the Solver Path for Your Hardware | Record device, mesh size and time per frame for a test scene on the target machine. |
| 16 | 06 Render output | Bake and Export Animation Caches | Reopen the scene or import the cache into the target engine and confirm frame count, frame rate and mesh match the solve. |
| 17 | QA and acceptance | Prove the Simulation Really Ran | Every stage has a screenshot or log, and the cloth motion changes when the character motion changes. |
| 18 | 06 Render output | Deliver the Character Garment Shot | Play the imported shot in the target engine and check frame rate, intersections and fabric look against the reference. |
