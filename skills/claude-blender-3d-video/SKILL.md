---
name: claude-blender-3d-video
description: Use Claude with Blender (official MCP, community MCP, or headless Python scripts) to build 3D models and scenes and replicate or create 3D videos. Use when the user gives a reference 3D video, frames, or images and wants the scene/model rebuilt in Blender, animated, and rendered. Covers route selection (code vs generator), measurable references, parts.json, per-part build/render/measure loops, character cleanup and rigging, and safety checks.
---

# Claude + Blender 3D Video

Source guide: `guides/video/2026-12-24-semichenkko-claude-blender-3d/` in the aiskills repo
(original article by Semichenko, https://x.com/i/article/2125599583636004864).
Read that folder's `original.md` for the full prompts and examples before a large build.
For animation, sound, and final rendering, pair this with
`guides/video/2026-12-23-woodxbt-opus-5.6-motion-studio/`.

Core principle: the secret is not the prompt. It is a rules file, a reference you can
measure, and numeric checks against that reference. Every fix that works is a sentence
with a number in it.

## Inputs to collect first

- Reference: video file/link, key frames, or images of the target scene/model.
- Deliverable: stills, turntable, or video; duration, aspect ratio, resolution, fps.
- What must match exactly (hero object/character, layout, colours) vs. what may vary.
- Machine facts: Blender version and binary path, Claude surface (Desktop MCP or
  Claude Code), GPU available or not, budget for generator services.

If the reference is a video, extract key frames first (start, main beats, end) and
confirm the shot list with the user before modelling.

## Safety, before anything runs

- The Blender MCP server runs model-generated code in Blender with no guards.
- Work on a copy of any .blend the user cares about; back up or commit before every
  large request. Keep API keys out of the chat.
- If an import "times out", check the scene before retrying; it usually finished and
  a retry creates a duplicate.
- Official and community Blender add-ons both use port 9876. Run one, disable the other.

## Choose the connection route

1. Official Blender MCP (recommended for exploring/fixing live): Blender 5.1+,
   add-on from blender.org/lab/mcp-server (drag-and-drop twice: repository first,
   then add-on), enable Allow Online Access, start MCP Bridge Server, drop the .mcpb
   into Claude Desktop Settings > Extensions, fully restart Claude.
2. Community MCP for Blender (older Blender, Cursor, Codex): adds Poly Haven,
   Sketchfab, Hunyuan3D hooks. Enable "Interface: MCP for Blender", press N for panel.
3. Headless scripts (best for repeatable builds): Claude Code writes Python and runs
   Blender in the background, no window. Every step is a rerunnable file; usually
   fewer tokens than MCP. On macOS the binary is
   /Applications/Blender.app/Contents/MacOS/Blender — record the exact path in
   CLAUDE.md once.

Mature workflow: explore live via MCP, then freeze what works into headless scripts.
Always test a new connection read-only first (ask Claude to name the objects in the
default scene) before letting it modify anything.

Model roles: use the fast workhorse model for parts, cleanup, rigs, and clips; use the
strongest reasoning model as director for long multi-step pipelines and consistency
checks. One-prompt task: workhorse. Plan that must survive several sessions: director
plans and checks, workhorse builds. The builder never grades its own work.

## Choose the modelling route by object

- Measurable with a ruler (props, buildings, vehicles, furniture, city blocks):
  build in pure code. Exact sizes, low triangle counts, every part editable by number.
- Must be sculpted (characters, animals, organic shapes): use a generator
  (Hunyuan3D on local GPU, or Tripo/Meshy), then clean, rig, and animate in Blender.
- Never build an organic character in pure code; it comes out as a toy robot.
- Generators are often needed less than expected: try code first for scenes, reserve
  the generator for the organic hero elements.

## Project rules file

Put a job description in the project CLAUDE.md before building, adapted from:

```markdown
You build 3D models in Blender with Python.
- Units: metres. Origin at the base centre. Forward is -Y
- Budget: [2,000] triangles per prop
- Max 3 materials, flat colours unless I say otherwise
- Bevel hard edges, apply modifiers before export
- After every change: render the same view as the reference, side by side with it
- Max 3 fix rounds, then stop and show me
- When I correct you, the correction goes into this file
- Nothing gets rendered for real until I say yes
```

The correction line compounds: later builds stop repeating earlier mistakes.

## Reference Claude can measure

Perspective references cannot be measured; Claude guesses and every guess is a gap.
For anything that must match, get orthographic views (front/side/top, same scale,
white background, flat colours, no shadows, nothing cropped), one view per file.
Supply any missing dimension by hand in cm.

## Numbers before geometry

Before modelling, write `parts.json`: every part with start/end along the length in cm,
height, width, colour, and which part it attaches to. Show the list and wait for the
user's OK. A wrong number here costs one line; after modelling it costs a rebuild.

## Build loop, one part per prompt

For each part: build from parts.json (bmesh in a Blender script, trace outline from the
side view, extrude to width, bevel), render next to the reference, list differences in
cm, fix and rerender, max 3 rounds. Fresh session per part; simple parts on the fast
model, outlines and joints on the strong model.

Assembly check before animation: gap between every part and its parent must be 0,
total triangles within budget, bounding size vs parts.json, renders from front, side,
and 3/4 views.

## Measure, do not eyeball

Self-grading lies. Compare numbers:
- Proportions measured from the reference first (e.g. head = 0.44 of length).
- Density: dark-pixel share inside the bounding box, render vs reference; below 0.8 fails.
- Gaps between parts in mm; contact points must touch.
- For video: foot slide, loop seam, and timing offsets in frames/ms.

Report checks as numbers with pass/fail, and list what could not be checked.

## Characters: generator in, Blender out

1. Turnaround sheet: front/side/back, orthographic, A-pose, empty hands.
2. Each view in its own slot; a side view in the back slot creates a second face.
3. Clean before bones: face forward, feet on z=0, merge vertices, fix normals,
   decimate a copy to budget, bake colour onto it.
4. Split the fused shell into parts (head, torso, arms, coat).
5. Joints from a grid render into joints.json; use Mixamo bone names.
6. Weights by rule: torso/coat 0 on arm bones, hands 100% on hand bones.
7. Animate on one rest pose; check foot slide and loop seams numerically; export FBX/GLB.

## From model to 3D video

1. Lock the scene/model with stills first; do not animate an unapproved model.
2. Plan beats from the reference video: one main pose/moment per beat, timings in one
   timing file shared by picture and sound.
3. Camera and light before animation: choose lens (35/50/85mm), one warm key light,
   contact shadows; compare 3 light setups as stills and let the user pick.
4. Animate with numeric motion values (frames, damping, squash), eyes lead the body,
   anticipation/action/settle on every move.
5. Render a draft, review frames against reference frames with a fresh critic
   (max 5 problems, each with a numeric fix), fix worst first, then final render.
6. Verify the final file: duration, resolution, fps, no black/frozen frames, loop seam
   if looping, loudness if it has sound. State what was not verified.

## Failure table

- Parts float -> reference was in perspective; redo orthographic refs and parts.json.
- Session limit on one prop -> split into one part per prompt/session.
- Toy-robot character -> organic shape built in code; switch to generator route.
- Second face on back of head -> turnaround view in the wrong slot.
- Clothes stretch when arm rises -> coat weighted to arm bones; fix weights by rule.
- Connection refused on 9876 -> bridge server not running, or both add-ons enabled.
- Duplicate objects after retry -> the first import actually finished; check scene first.

## Deliverables

- The .blend and/or exported GLB/FBX, the scripts that rebuild it, parts.json,
  reference stills vs render stills, and the final video file when requested.
- A short report: route used, checks run with numbers, known flaws, what to fix next.
