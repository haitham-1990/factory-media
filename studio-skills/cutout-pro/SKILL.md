---
name: cutout-pro
description: Prepare reviewed, high-resolution RGBA photo cutouts for editorial collage and Arabic motion graphics.
---
# Cutout Pro
Use the highest-resolution authentic, rights-cleared image available; retain original file and attribution. Reject previews and blurry sources if better originals exist. Keep subject-specific segmentation, mask corrections, alpha refinement and foreground recovery separate. No AI image reconstruction or invented photographic detail.

## Model selection
- Fast CPU preview: Rembg u2netp; weight license is a separate check.
- General quality: BiRefNet general lite via Rembg ONNX. Full general is an optional heavier alternative. Model source https://huggingface.co/ZhengPeng7/BiRefNet_lite declares MIT; verify exact exported checkpoint rights before commercial use.
- Select specific person or prop: SAM 2.1 tiny, using a manually reviewed box. Code and official checkpoints Apache-2.0; https://github.com/facebookresearch/sam2 and https://huggingface.co/facebook/sam2.1-hiera-tiny.
- Refine boundary: PyMatting (MIT), or ViTMatte small with trimap. ViTMatte repository MIT, HF checkpoint card declares Apache-2.0; the card is written by HF, review training data/checkpoint terms before publishing. https://github.com/hustvl/ViTMatte and https://huggingface.co/hustvl/vitmatte-small-composition-1k.
- Use standard local ONNX and built-in Transformers, safetensors only; no trust_remote_code or paid service. Record revisions and SHA-256. CPU resource caps; never assume all models are installed in ChatGPT or claim tests succeeded before checking CI.

## Running
Use Python 3.11 and install rembg[cpu]==2.0.72 pymatting==1.1.16. Optional SAM2 and ViTMatte require CPU torch==2.8.0 torchvision==0.23.0 and transformers==4.57.3. See .github/workflows/cutout-pro.yml for exact steps. GitHub runners are ephemeral.
Examples:
```sh
python studio-tools/cutout_pro.py source.jpg --model birefnet-general-lite --refine pymatting --out assets/subject
python studio-tools/cutout_pro.py source.jpg --model sam2 --box 110 80 670 950 --refine pymatting --out assets/person
python studio-tools/cutout_pro.py source.jpg --mask reviewed.png --refine vitmatte --out assets/detail
```
Box coordinates are examples, not automatic prompts. Supply a source-resolution mask for correction. Set working max side as appropriate for available RAM; output remains source dimensions but small working grids cannot restore lost detail.

## Acceptance gate
Inspect raw and refined PNG at 100% and planned maximum zoom on light, dark and saturated backgrounds. Hair, fingers, book pages, clothing, and transparent edges must be intact. Remove colored halos; reject clipped limbs, holes, incorrectly merged subjects and lost fine features. Never claim pixel accuracy from alpha statistics alone. Preserve opaque colors. Mask corrections are legitimate editorial manipulation; label visual composites when required. Avoid unnecessary white borders and generic stickers; use a subtle contact shadow only where composition calls for it. Export full registration PNG, tightly cropped PNG, trimap, proof and report. Keep sources, manual visual review and rights signoff together.
For every scene: quiet simple background, distinct meaningful cutouts, moderate number of layers, energetic purposeful independent animation, connected Arabic text. No recurring top marker, footer, progress bar or handle unless explicitly requested. No publishing, Work, or ElevenLabs.
