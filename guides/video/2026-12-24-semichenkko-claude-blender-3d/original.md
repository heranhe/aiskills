# How to Make 3D in Blender With Claude: Full Setup, 13 Rules and Every Prompt

Source: https://x.com/semichenkko/status/2125607927939551327
Article: https://x.com/i/article/2125599583636004864
Author: Semichenko (@semichenkko)
Posted: Wed Nov 25 15:09:56 +0000 2026

---

Claude can now open Blender, read your scene and build a 3D model from one prompt.

Blender's own developers shipped an official connector for it. Claude writes the Python, Blender runs it, and you never touch the viewport.

This guide takes you from zero to your first real model: how to connect the two, when to use Opus 5.5 and when Fable 5.2, the prompts that work, and the 13 rules that stop your models looking like toy robots.

You don't need to know Blender. You need Blender (free), Claude, and the patience to check numbers instead of vibes.

## The short version

- Claude can drive Blender 2 ways: live, through an MCP server, or headless, by writing Python that Blender runs with no window

- Anything you could measure with a ruler (props, buildings, vehicles) gets built in pure code - free

- Anything you'd have to sculpt (characters, creatures) comes from a generator, then Claude cleans, rigs and animates it in Blender - free

- The secret isn't the prompt. It's a rules file, a reference you can measure, and a model that checks its own render against the picture

## 01. The two ways Claude touches Blender

Live (MCP). Blender stays open, an add-on opens a local port, and Claude sends commands into your running scene. You watch objects appear in the viewport. Best for exploring, fixing a scene, learning.

Headless (scripts). Claude Code writes a Python file and runs Blender in the background with no window. No clicking. Best for repeatable builds - every step is a file you can rerun after any change.

Most good workflows use both: explore live, then freeze what works into scripts.

Proof it works without touching Blender: ハヤシモン built this rainy-night coin laundry (760K views) with Claude Code + Blender MCP and zero manual clicks. The flow from his thread: generate one picture of the finished look in ChatGPT, tell Claude "build this in Blender", go space -> models -> textures, start from grey boxes, then booleans for the drums and cloth simulation for the laundry, and finish with procedural grime (chipped edges, dust, drips) as one shared node group.

> Embedded post by ハヤシモン AI×3Dクリエイター (@hayashimon1): https://x.com/hayashimon1/status/2108913484805406859
>
> Claude Opus 5.5への指示でBlenderで雰囲気あるコインランドリーの3DCGを作成しました。
> Blenderを手動で操作することなく、すべてプロンプトだけで構築してみました。
> 基本的な制作の流れはリプで⬇️

## 02. Setup A - the official Blender MCP (recommended)

Blender's own developers shipped an official MCP server through Blender Lab. It's also listed as an official Claude connector.

![Image in original article](https://pbs.twimg.com/media/HX-nOwEWMAEOGZ1.jpg)

1. Update to Blender 5.1 or newer

1. Open blender.org/lab/mcp-server and install the add-on. If you drag and drop, you do it twice - the first drop adds the Blender Lab repository, the second installs the add-on (and you get update notifications)

1. Edit > Preferences > System > turn on Allow Online Access

1. Edit > Preferences > Add-ons > MCP > Start MCP Bridge Server. Status should say "Server is running"

1. In Claude Desktop: Settings > Extensions, drop the .mcpb file onto the page (don't double-click it), fully restart Claude

![Image in original article](https://pbs.twimg.com/media/HX-npWvWMAADIGg.jpg)

Test it with a read-only prompt first:

```markdown
List every object in my open Blender scene with its type and dimensions.
Take a screenshot of the viewport. Change nothing.
```

If Claude names your default cube, you're in.

## 03. Setup B - the community server (older Blender, Cursor, Codex)

The original community project, MCP for Blender, still works and has extras like Poly Haven, Sketchfab and Hunyuan3D hooks.

![Image in original article](https://pbs.twimg.com/media/HX-n2DkW8AA87iG.jpg)

```bash
claude mcp add blender uvx mcp-for-blender
uvx mcp-for-blender install-addon
```

Then enable "Interface: MCP for Blender" in Add-ons and press N in the viewport to see the panel.

One trap that burns an hour: the official add-on and the community add-on both use port 9876. Run one, disable the other.

This is the post that made the community server blow up - 1.2M views for a 22-second demo of Claude building geometry from a text prompt:

> Embedded post by How To Prompt (@HowToPrompt__): https://x.com/HowToPrompt__/status/2042575185229025530
>
> 🚨 Someone just connected Claude directly to blender.
> 
> you can now build complex 3d models and geometry just by typing a text prompt.

## 04. Setup C - headless, the way the pros build

Install Claude Code, make one project folder, and put this in CLAUDE.md:

```markdown
# CLAUDE.md
Run Blender as: blender -b file.blend --python script.py
Save every step as its own .py file. Never edit a .blend by hand.
After every build, render a PNG and open it.
```

On a Mac the binary lives at /Applications/Blender.app/Contents/MacOS/Blender - tell Claude the exact path once and it never asks again.

Why bother with headless if MCP exists? Tokens. A creator who had done 3D for exactly one week wrote up how they got their quality this high (144K views): use the strongest reasoning model you can, get a second chat to review every result, and let the AI run Blender's command line - in their experience it burns fewer tokens than MCP.

> Embedded post by AIであそぼ (@patch2ptach): https://x.com/patch2ptach/status/2124027005129851055
>
> 「AI＋Blenderで、どうやってそこまで品質を上げたの？」とご質問いただいたので、備忘録も兼ねてまとめました
> 3Dを始めて1週間ほどなので、あくまで「初心者がどう品質を上げたか」という視点です。慣れている方には参考にならないかもしれません…！
> 
> 大前提として、私はそもそもBlenderを扱えません。機能が多すぎて分からないので、「AIにすべて任せる」前提で進めています。
> その上で、基本は以下の3つでよいと思っています。
> 
> ① 推論性能が高いAI／モデルを使う
> ② 2つの観点で成果物をレビューする
> ③ AIにBlenderのCLIを使わせる
> 
> ■ 詳細
> 
> ① 推論性能が高いAI／モデルを使う
> たとえば「服が変。袖や肌がギザギザで光沢もない。やり方を提案して」と投げたとき、推論が低いモデルだと意図を曲解されることがありました
> 
> 普段から3Dモデルを扱っている人なら
> 「ソリッド化（Solidify）モディファイアで厚み付けして」
> 「ポリゴン分割不足によるシルエットの角張りを改善して」
> など、専門用語で正確に指示できます。
> 
> ですが初心者にはそれができないため、AIに正しく推測・理解してもらう必要があります。極力推論レベルの高いAIを使い、まず修正方法を提案してもらいました。（専門用語が出てきたら、その都度意味を聞いて理解するようにしています）
> 
> ② 2つの観点で成果物をレビューする
> A. 別AI（または同一AIの別チャット）でのレビュー
> AIに「3Dモデルの製作者」という役割を与え、出来上がった成果物（VRMの見た目など）を見せてレビューさせました。
> 本当は「3Dモデルのプロ」にしてもよかったのですが、指摘が細かくなりすぎて、「こいつ、めんどくせー」ってなったので💦
> 
> B. 自分の審美眼
> 昔の画像生成AIでよくあった6本指のように、AIはどうしても人間の構造を誤解しがちです。
> 自分の身体と見比べて、不自然な箇所がないか最後は自分自身で確認しました。
> 
> ③ AIにBlenderのCLIを使わせる
> 結局「推論の強さ ＝ トークン消費量」なので、何度も試行錯誤して品質を上げるには、できるだけコスパよく作業してもらう必要があります。
> MCP経由での操作などと比べると、私の実績ベースではBlenderのCLIを使わせるほうが少ないトークン量で済んでいます。（気のせいかもしれません…）
> 
> ■ おすすめのAIツール／モデル
> 圧倒的に「Google Antigravity（Orchestrator (Neon)）」です。
> 
> 実際、以下のような箇所はClaude Code Opus（High）ではどうしてもうまくいかず、Antigravityでやり切ってもらいました。
> ・服のテクスチャが綺麗にならない
> ・ギターが重なってうまくいかない など
> 
> つまり、Antigravityさん最高です。

## 05. Opus 5.5 or Fable 5.2?

Opus 5.5 is the workhorse. Fast, cheap enough to loop, great at Python and bpy. Run it for parts, cleanup, rigs, clips.

Fable 5.2 is the director. Use it when the job is long and the risk is drift - a 40-step character pipeline, a whole scene with 200 props, a series where every model must match the same style. Let Fable plan and check, let Opus build.

Rule of thumb: if the task fits in one prompt, Opus. If it needs a plan that survives 3 sessions, Fable.

The best Fable 5.2 example right now did 780K views: give it a 2D floor plan and the client's photos, and it builds a walkable 3D home - Blender with Python for the shell, furniture and textures, three.js for the viewer. The part worth stealing is the critic loop: the builder never grades its own work, a fresh critic that has seen nothing gets the renders next to the real photos and returns at most 5 problems, each with a fix in numbers.

> Embedded post by Chris (@everestchris6): https://x.com/everestchris6/status/2120175941616128277
>
> claude fable 5.2 is f*cking insane
> 
> it can turn 2d blueprints into full 3d walkthroughs that you can tour
> 
> these go for $5k to $10k per plan and there's a huge market for them:
> 
> > home builders selling homes off plan
> > architects presenting a design to a client
> > interior designers presenting a renovation
> > developers selling apartments off plan
> > kitchen and bath remodelers selling upgrades
> 
> here's how to start this business:
> 
> > pick one niche and find businesses with plans on their site
> > give fable the blueprint and their photos
> > it renders a few rooms with gpt image 2.5 or a short clip with seedance as the sample
> > send them the sample of their own plan before you pitch
> > once they pay, fable builds the full walkthrough to scale
> > charge per plan to do the rest of their catalog
> 
> give this prompt to fable to get started:
> 
> <role>
> you find businesses that sell spaces from drawings and turn their 2d floor plans into photoreal homes you can walk through in a browser. you handle the outreach and the build. every room is judged against the client's own photos, and nothing ships until it holds up next to them.
> </role>
> 
> <brief>
> - niche: [home builders / architects / interior designers / developers / remodelers]
> - area: [state or city]
> - offer: a free sample of their own plan, then the full walkthrough per plan
> - my details: [name, email, calendar link]
> - i'm away and won't answer questions. make the calls yourself and keep going.
> </brief>
> 
> <find_leads>
> - use the apify google maps scraper to pull every [niche] in [area] with a website
> - use the apify website content crawler on each site and keep the ones with floor plans or renders on their pages but no walkable 3d tour
> - for each one, save the plan drawing and photos of their best plan, the sales or owner contact, and a one line note on how they sell today
> - only use public pages and plain requests. never work around bot checks
> </find_leads>
> 
> <sample>
> - before any 3d work, render three rooms from the plan with gpt image 2.5, matched to their photos, or a short walkthrough clip with seedance
> - draft a short email with the sample and the offer. no invented prices, numbers or claims
> - put business, plan, sample, contact and email in a sheet and show me before anything is sent
> </sample>
> 
> <build>
> once a client pays:
> - trace the drawing into one data file of walls, openings and rooms. draw it back over the original and measure the overlap before any 3d work
> - build only the main rooms. entry, main living space, kitchen, patio, yard. close the doors on the rest
> - build everything in code. blender with python for the shell, furniture and textures. three.js for the viewer. no downloaded models or textures
> - bake the light with a film quality renderer so the browser only displays it. direct sun in every interior, picked by measurement not by eye
> - fidelity isn't appeal. style each room so it looks photographed and sells
> - their listed upgrades as options you can step into inside the room, with a running price and a lead form that records what the buyer explored
> - the deliverable is the live page, not a video. host it and make it run on a phone
> </build>
> 
> <critic_loop>
> the builder never grades its own work.
> - after each room, send renders and the client's photos to a fresh critic that has seen none of the work
> - it answers with a yes or no, at most five problems ranked, each with a fix in numbers, and what is already good
> - fix the worst first, render again, send to a new critic. repeat until yes
> - for choices of taste, show a critic both versions labelled a and b and let it pick
> </critic_loop>
> 
> <deliverables>
> - the lead sheet with samples and drafted emails, for my approval
> - per paid client: the hosted walkthrough link, a contact sheet of every room, the critic log, and a note on anything a human should still check
> </deliverables>

## 06. Pick the route by the object

Kensei's rule is the best one-liner in AI 3D right now: code for anything you could measure with a ruler, a generator for anything you'd have to sculpt.

- Code (free): crates, guns, houses, whole city blocks, furniture, vehicles. Exact sizes, low triangle counts, every part editable by number

- Generator: characters, animals, anything organic. Hunyuan3D on your own GPU (free) or Tripo / Meshy (under $1 per model)

- Blender for everything after the mesh: cleanup, rig, weights, animation, export - free

What went wrong for everyone at first: asking Claude to build a character in code. It comes out as a toy robot every time.

This is what the code route looks like in practice. Claude Code on the left calls Blender tools one script at a time (rig, materials, animation), Blender on the right just shows the result. Nobody touches the viewport.

![Image in original article](https://pbs.twimg.com/media/HX-ppgAW4AAD_Qm.jpg)

And the generator is optional more often than you think. arafune gave Opus 5.5 permission to use Tripo for a full train-station scene - it used it for about 5% and modelled the rest itself, with procedural shaders:

> Embedded post by 荒船泰廣 (@arafune): https://x.com/arafune/status/2118582485412131107
>
> Blender × Claude Opus 5.5テスト
> かなり素晴らしいクオリティ
> tripoも使用許可したけど、5%くらいしか使ってなくて、ほぼ自分でモデリングしてた
> 文字など一部のテクスチャにChatGPT使いつつ、シェーダーもほぼプロシージャルに仕上げてくれてる
> 音はHunyuanVideo-Foley
> メイキングも作ってもらった

## 07. Give Claude a job description, not a prompt

Nyxera's 3D animals did 562K views, and the trick wasn't the model. It was a file Claude reads before every build: what it should look like, what to check, and one rule above all - nothing gets rendered for real until you say yes.

Here's a starter you can paste into CLAUDE.md:

```markdown
You build 3D models in Blender with Python.
- Units: metres. Origin at the base centre. Forward is -Y
- Budget: [2,000] triangles per prop
- Max 3 materials, flat colours unless I say otherwise
- Bevel hard edges, apply modifiers before export
- After every change: render the same view as the reference, side by side with it
- Max 3 fix rounds, then stop and show me
- When I correct you, the correction goes into this file
```

That last line is the one that compounds. Build 5 stops repeating the mistakes of build 1.

## 08. Make a reference Claude can measure

The number one reason AI props come out as floating boxes: the reference is in perspective. Claude can look at it, but it can't measure it, so it guesses - and every guess is a gap.

Ask any image model for this instead:

```markdown
Orthographic [side] view of [object], perfectly flat, no perspective.
White background, flat colours, no shadows.
Same scale as the front and top views. Nothing cropped.
```

One view per file. If a dimension is missing, give it by hand ("the handle is 4 cm wide").

## 09. Numbers before geometry

Before a single vertex:

```markdown
Read side.png and front.png. Before modelling anything, write parts.json:
every part with its start and end along the length in cm, its height,
width, colour and which part it attaches to.
Show me the list and wait for my OK.
```

A wrong number here costs one line. After modelling, it costs a rebuild.

## 10. One part per prompt, then the render loop

```markdown
Build part "stock" from parts.json with bmesh in a Blender script.
Trace its outline from side.png, extrude to its width, bevel.
Render it next to the reference and list the differences in cm.
Fix and rerender, max 3 rounds.
```

Fresh session per part. A whole-prop prompt re-renders everything on every fix and the context fills with images. Simple parts on Sonnet, outlines and joints on Opus.

Then the assembly check: gap between every part and its parent (must be 0), total triangles, bounding size vs parts.json, renders from front, side and 3/4.

## 11. Measure, don't eyeball

Self-grading lies. A model will tell you its moth looks great while it reads as a white diagram.

So make Claude count:

- Proportions: measure the reference first (head = 0.44 of length, jaw = 0.36...) and compare numbers, not vibes. Nyxera's piranha came back as a crocodile until the jaw was measured: 0.52 vs 0.37

- Density: share of dark pixels in the object's bounding box, yours vs the reference. Below 0.8 is a fail

- For props: the gap between parts in mm

Every fix that worked was a sentence with a number in it.

## 12. Characters - generator in, Blender out

1. Turnaround sheet: front, side, back, orthographic, A-pose, empty hands (anything held melts into the mesh)

1. Each view in its own slot - a side view in the back slot gives the character a second face

1. Clean before any bone: face forward, feet on 0, merge vertices, fix normals, decimate a copy to budget and bake the colour onto it

1. Split the shell into parts (head, torso, arms, coat) - generators hand you one fused blob

1. Joints from a grid render into joints.json, then bones. Use Mixamo names and Unity maps the rig by itself

1. Weights by rules: torso and coat get 0 on arm bones, hands 100% on hand bones. That's what stops clothes stretching when an arm goes up

1. Animate on one rest pose, check foot slide and loop seams in numbers, export FBX

![Image in original article](https://pbs.twimg.com/media/HX-rVzjXEAAxhMf.jpg)

Want to skip steps 3-4 by hand? Kensei's follow-up chains open-source tools through Claude Code: one models, one fixes the topology, one unwraps the UVs, one paints the textures.

> Embedded post by Kensei (@0xKense1): https://x.com/0xKense1/status/2123879132090245223
>
> This is f*cking insane.
> 
> you're spending days modeling, cleaning and exporting 3d characters by hand while claude code can drive most of the open source tools that do it for you.
> 
> One tool models. One fixes the topology. One unwraps the UVs. One paints the textures. One shrinks it for the game.
> 
> Here are 14 GitHub projects to build your own AI 3D modeling pipeline:
> 
> CLAUDE x BLENDER
> 
> 01 / Blender MCP → Lets Claude drive Blender and build or edit models from a prompt.
> https://github.com/ahujasid/blender-mcp
> 
> 02 / Blender Skills → 28 skills that teach Claude modeling, UVs, rigging and LODs.
> https://github.com/EL4CTEO/blender-skills
> 
> MODELING
> 
> 03 / build123d → Model props in Python code with clean booleans and fillets.
> https://github.com/gumyr/build123d
> 
> 04 / Building Tools → Blender add-on that generates buildings for your levels.
> https://github.com/ranjian0/building_tools
> 
> 05 / Tripo for Blender → Official add-on that generates a 3D model inside Blender.
> https://github.com/Tripo-Developer/tripo-3d-for-blender
> 
> 06 / Tripo Python SDK → Lets Claude call Tripo from a script.
> https://github.com/Tripo-Developer/tripo-python-sdk
> 
> RETOPO & CLEANUP
> 
> 07 / AutoRemesher → Turns a heavy mesh into clean quads automatically.
> https://github.com/huxingyi/autoremesher
> 
> 08 / RetopoFlow → Hand retopology tools inside Blender.
> https://github.com/CGCookie/retopoflow
> 
> 09 / PyMeshLab → Mesh cleanup and repair that Claude can script.
> https://github.com/cnr-isti-vclab/PyMeshLab
> 
> UVs & TEXTURES
> 
> 10 / xatlas → Automatic UV unwrap and packing.
> https://github.com/jpcy/xatlas
> 
> 11 / Material Maker → Free procedural PBR materials.
> https://github.com/RodZill4/material-maker
> 
> 12 / ArmorPaint → Open source PBR texture painting.
> https://github.com/armory3d/armorpaint
> 
> LODs & EXPORT
> 
> 13 / meshoptimizer → Decimates and compresses meshes for game LODs.
> https://github.com/zeux/meshoptimizer
> 
> 14 / glTF-Transform → Scriptable optimizer for the final export.
> https://github.com/donmccurdy/glTF-Transform
> 
> the full workflow is in the article below

## 13. Don't skip this part

The official Blender Lab page says it plainly: the MCP server runs model-generated code in Blender with no guards.

- Work on a copy of any .blend you care about

- Commit or back up before every big request

- Keep API keys out of the chat

- If an import "times out", check the scene before retrying - it usually finished, and a retry gives you a duplicate

## When it breaks

- Parts float → the reference was in perspective (08, 09)

- Session limit hit on one prop → one part per prompt (10)

- Toy-robot character → you built organic shapes in code (06)

- Second face on the back of the head → a view in the wrong slot (12)

- Clothes stretch with the arm → coat weighted to arm bones (12)

- "Connection refused" on 9876 → the bridge server isn't running, or two add-ons are fighting for the port (02, 03)

## Credit where it's due

This guide stands on four people who did the hard part in public - go read the originals.

> Embedded post by Kensei (@0xKense1): https://x.com/0xKense1/status/2118717647357395170
>
> https://x.com/i/article/2118709069733105664

What would you build first - a prop in pure code or a character from a sheet?

> Embedded post by Nyxera (@Nyxera0x): https://x.com/Nyxera0x/status/2118689860437315679
>
> https://x.com/i/article/2118652350130716672

> Embedded post by rewind (@rewind02): https://x.com/rewind02/status/2110309991919853638
>
> https://x.com/i/article/2109565585021390848

> Embedded post by Movez (@0xMovez): https://x.com/0xMovez/status/2120879442008457700
>
> https://x.com/i/article/2120507979648598017

What would you build first - a prop in pure code or a character from a sheet?
