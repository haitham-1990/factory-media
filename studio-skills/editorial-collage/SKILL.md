---
name: editorial-collage
description: Original art direction and production method for Arabic editorial photomontage, static social graphics and fast paced collage motion.
---
# Editorial collage studio
## Research references (2026-12-05)
- https://github.com/SousekiL/vox-style-video — MIT according to README; useful cadence, frame holds, paper, cutout treatments and sound cues; macOS-specific cutout tool is not a Linux solution. No generated sample assets in our factual graphics.
- https://github.com/galokme/MixMatter — source-aware reconstruction, visual anchors and print texture; review license and dependencies before adopting code.
- https://github.com/prakhar2603/collage-skill — voice-synchronized object entrances and paper transitions; review license and dependencies.
- https://github.com/polgarp/collage-design — composition and found-image collage; review license before reuse.
- https://github.com/danielgatis/rembg and https://github.com/pymatting/pymatting — matte estimation and edge cleanup. Check model weights license separately; no unreviewed model installation.
- https://github.com/x3allamerican/design-skills — editorial typography and design craft; verify license.
These are research links, not a claim of installed or tested upstream code.

## Art direction before production
1. Write the message in one sentence. Choose one visual metaphor and one dominant subject. Sketch at thumbnail size. Avoid dashboards, grids of cards, ornamental icons, generic stock-photo layouts.
2. Select source photos by silhouette, resolution, perspective, lighting and rights. Preserve authentic identity/objects; never fabricate evidence. Plan foreground, midground, background, and one typographic layer. Cropping, juxtaposition and scale are meaning-bearing decisions.
3. Cut each semantic object separately into straight-alpha PNG with padding. Preserve original + mask + attribution; compare on black, white, saturated backgrounds at 100%. Repair fringes without deleting identity details. Do not invent missing image area; use a separate designed paper plate.
4. Use original print treatments: restrained two-color mapping, halftone, paper fibers, torn edges, ink stamps. One accent, intentional whitespace, no ubiquitous sticker outlines or random grunge. Do not texture small Arabic text. Use properly shaped type and optical alignment.
5. Design static X graphic independently, with a compelling dominant crop, concise headline and unobtrusive source line. Adapt formats by recomposition, not just resizing.
6. Motion: establish a still composition per beat, then animate individual cutouts, masks and camera independently. Try stepped motion at 12 poses/s within 30fps, rapid 6–12 frame entrances, hard cuts or material-driven transitions where appropriate. Keep reading time adequate; vary rhythm instead of applying the same speed everywhere. Test with and without stepped cadence.
7. Align visual change with spoken semantic cue; use SFX precisely and sparingly. No ElevenLabs or Work. No auto-publication.
8. Reject generic templates even if render passes. Review composition, hierarchy, meaningful metaphor, source rights, edges, motion and audio. Compare before/after at phone scale. Archive original code and outputs in isolated branch with source manifest.

## Quality scoring (human review, not automated certification)
Composition/metaphor 25; typography 20; image selection/cutout 20; texture/color 15; clarity and factual grounding 15; technical finish 5. Motion adds a separate pacing/sync check. Rights/accuracy failure blocks publication independently of score.
