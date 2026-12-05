---
name: creative-direction-pack
description: Select and apply cinematic shotcraft, continuous motion, editorial design, maps, sound and visual QA for original Arabic X content.
---
# Creative direction pack
Read studio-v2/DESIGN.md first. The approved visual identity is authoritative over external skill examples. Before a render, privately propose three distinct visual metaphors and choose one; build a shot list with the purpose, subject, camera, motion timing, text and audio cue of each shot. Do not reuse generic decorative templates.
## Sources and routing
- [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft): shot recipes, motivated camera, beat timing. Apache-2.0; 46 selected reference files.
- [Bang Motion](https://github.com/bangtutorial/bang-motion): continuous world, object-driven cuts, avoid slides. MIT; 11 files.
- [DESIGN.md](https://github.com/google-labs-code/design.md): design tokens and rationale. Apache-2.0; 7 files; CLI 0.4.0 installed.
- [OpenMontage](https://github.com/OpenMontageInc/OpenMontage): conceptual pipeline reference only. AGPL-3.0; no code copied or runtime installed. Do not invoke provider APIs.
- [Emil Kowalski Skills](https://github.com/emilkowalski/skills): easing and motion critique. MIT; 33 files.
- [Map Animation](https://github.com/iart-ai/map-animation-skills): projected GeoJSON/SVG maps, routes and labels, no unlicensed map tiles. MIT; 6 files.
- [Gemini DemoLab](https://github.com/google-gemini/demolab): frontend design principles adapted to editorial art direction. Apache-2.0; 3 files; no Gemini API.
- [Tone.js](https://github.com/Tonejs/Tone.js): original sound cues, beat synchronization. MIT; 2 reference files; version 15.1.22 installed.
- [React Bits](https://github.com/DavidHDev/react-bits): visual inspiration only, MIT + Commons Clause per README; no copied code or dependency.
- [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp): browser QA for isolated local previews, no personal browser or telemetry. Apache-2.0; 30 files; version 1.15.0 installed, not connected as an MCP server.
- [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance): modern CSS, animation performance. Apache-2.0; 46 files.
## Evidence and reproduction
2026-12-05: workflow [47561066971](https://github.com/haitham-1990/factory-media/actions/runs/47561066971) succeeded in both jobs. 184 files fetched across nine passive reference bundles; two sources registered as link-only. Reference manifest contains immutable source revisions, hashes and licenses. Runtime package installation used --ignore-scripts, not a functional rendering or MCP test. No upstream scripts were executed. Archives have seven-day retention; the installer and exact top-level package versions persist in GitHub. Review nested licenses and dependencies and audit results before executing or redistributing; download references through studio-tools/install_creative_pack.py when needed.
## Production gate
Use the skills selectively, build an original short prototype for each adopted technique, compare against previous work, and retain only improvements. Use Cutout Pro for clean layered PNG, Arabic connected typography, restrained layout, meaningful cuts, and actual playback QA. Use existing FFmpeg/Remotion/HyperFrames where verified. No Work, ElevenLabs, paid provider, publication, or unlicensed source media. Do not claim reference acquisition equals permanent ChatGPT installation or artistic improvement.
