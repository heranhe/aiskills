# The 18 repos, honestly

Checked on 23 December 2026. Projects move, so read the README before you install. Read only the entries you need.

**Licence traps first**

- **LYGIA:** Prosperity 3.0.0. Free for noncommercial work, 30 day trial for commercial. Sponsors and contributors get other terms.
- **GSAP:** free, also for commercial work, but under its own licence. Not for no-code animation builders that compete with Webflow.
- **Unreal MCP:** README shows an MIT badge, the repo has no licence file.
- **MCP for Blender:** GPL-3.0. Your renders are not affected. Changed or bundled add-on code stays GPL.
- **CesiumJS:** code is Apache-2.0, the map data has its own terms and credit line. Keep the credit visible.

## Browser 3D

### Three.js · `mrdoob/three.js` · MIT
`npm install three`. The base for most films here. Use `setPixelRatio(devicePixelRatio)` and `setSize(width, height)`, turn on antialias,
use physical lights, one tone mapping step. **By `t`:** never use `Clock`. Put all positions in one function of `t`,
call `renderer.render` once per `seek`. **Watch:** shadow maps need a tight frustum around the hero or they go soft and blocky.

### Postprocessing · `pmndrs/postprocessing` · Zlib
`npm install three postprocessing`. Bloom, focus, grain, god rays, grading. Use `HalfFloatType` buffers, no tone mapping on the
renderer, a tone mapping effect at the end. Check which three.js versions it accepts, there is an upper limit.
**By `t`:** grain changes by time, so pass a fixed delta to `composer.render(delta)` or leave grain for ffmpeg.

### GPU Pathtracer · `gkjohnson/three-gpu-pathtracer` · MIT
`npm install three-gpu-pathtracer three-mesh-bvh three`. Needs WebGPU and a real GPU. The WebGPU version is marked as not stable
yet, so lock both package versions. Standard and Physical materials only. **By `t`:** set the scene, reset, call `renderSample()`
a fixed number of times, then capture. Time 10 frames before you promise a film.

### LYGIA · `patriciogonzalezvivo/lygia` · Prosperity 3.0.0
`npx degit https://github.com/patriciogonzalezvivo/lygia.git lygia`. Small shader functions you `#include`. A browser does not
know `#include`: use a bundler plugin or their resolver. Blocks, not a finished ocean. **By `t`:** easy, time is a uniform.

### three.quarks · `Alchemist0823/three.quarks` · MIT
`npm install three.quarks`. One `BatchedRenderer`, many systems, `update(delta)`. **By `t`:** it uses `Math.random` and keeps state.
Seed `Math.random` first, step from 0 to `t` with a fixed delta, start over when `t` goes back. Rendering in order keeps it fast.

### CesiumJS · `CesiumGS/cesium` · Apache-2.0
`npm install cesium --save`. Real terrain, imagery, 3D Tiles. Hosted data needs the user's own Cesium ion token: ask them to put it
in place, never write it into a file you share. **By `t`:** set clock and camera yourself, then wait until all tiles are loaded before capture.

### meshoptimizer · `zeux/meshoptimizer` · MIT
`npm install -g gltfpack`, then `gltfpack -i scene.glb -o small.glb -si 0.3 -cc`. In three.js set `MeshoptDecoder` on the GLTF loader.
`-si 0.3` aims for 30% of the triangles. Compare a close-up against the original, silhouettes go first.

### Rapier · `dimforge/rapier` · Apache-2.0
`npm install @dimforge/rapier3d-compat`, `await RAPIER.init()`, then `world.step()` with a fixed timestep. Has a ray-cast vehicle
controller. **By `t`:** simulate everything once inside `ready`, store positions and rotations per film frame, `seek` only reads.
**Watch:** give things real size and mass. Fast small objects need continuous collision detection or they pass through walls.

## Blender and heavy tools

### MCP for Blender · `ahujasid/mcp-for-blender` · GPL-3.0
`uvx mcp-for-blender setup` (needs uv and Blender), or `claude mcp add blender uvx mcp-for-blender` plus the add-on.
It can run any Python in Blender: `BLENDER_MCP_SAFE_MODE=1` checks scripts first. AI model generators inside need keys or a paid plan,
the user decides about that. Save a new `.blend` before big changes.
Without the MCP you can still script it: `blender -b -P build.py -- --frame 42`.

### Blender Skills · `arjun988/blender-skills` · MIT
`git clone https://github.com/arjun988/blender-skills.git`, then copy the 2 to 4 skill folders you need into `.claude/skills`. There are
95 of them and every description takes room in context. They expect the Blender MCP.

### Infinigen · `princeton-vl/infinigen` · BSD-3-Clause
Read [the docs](https://infinigen.cs.princeton.edu/docs/latest/). Full nature scenes need Linux or Mac, single objects on Windows are
marked experimental. Grow one asset, export it, look at it, then change the seed. Note the seeds.

### UniRig · `VAST-AI-Research/UniRig` · MIT
Predicts a skeleton and skin weights. NVIDIA GPU with 8 GB or more, Python 3.11, several CUDA packages, bash scripts.
It makes **no** motion. Test elbows and knees at 60 degrees before you animate. The same team now points to SkinTokens as the
successor, which asks for 14 GB.

### Genesis World · `Genesis-Embodied-AI/genesis-world` · Apache-2.0
`pip install genesis-world` (Python 3.12 to 3.14) plus PyTorch, so several GB. Rigid, soft, cloth, liquid, sand in one scene.
Made for robots, great for "what really happens when". Bake to files, then render from the files.

### Unreal MCP · `chongdashu/unreal-mcp` · no licence file
Unreal 5.5+ and a C++ build of the plugin. Last update April 2025, marked experimental by its author. It places actors, edits Blueprints
and moves the view, no more. Look for a maintained Unreal MCP first, for example `ChiR24/Unreal_mcp` (MIT). Compare licence and last update.

## Motion design and sound

### GSAP · `greensock/GSAP` · own free licence
`npm install gsap`. Build one `gsap.timeline({ paused: true })`. **By `t`:** `tl.seek(t)`, nothing else moves. No `delayedCall`,
no ScrollTrigger in a film.

### Lottie · `airbnb/lottie-web` · MIT
`npm install lottie-web`. You can write the JSON by code, After Effects is just the usual way. **By `t`:** `autoplay: false`, then
`anim.goToAndStop(t * fps, true)`. Effects and expressions are only partly supported, so stay with shapes, masks and transforms.

### HyperFrames · `heygen-com/hyperframes` · Apache-2.0
`npx hyperframes init my-video`, `preview`, `render`. Needs Node 22.19+ and ffmpeg. It is a full HTML to MP4 pipeline with its own skills:
when you use it, let it own the clock and the export, and keep our look loop and checks.

### Tone.js · `Tonejs/Tone.js` · MIT
`npm install tone`. Live sound needs a click first. For a film use `Tone.Offline` and save a WAV. Keep the notes as JSON and let the
picture read the same JSON, then sync cannot drift.
