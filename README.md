# Octopus Increase

The collection of MCP servers, skills and CLIs, enabled on demand rather than being installed 24/7, consuming more of the context window than necessary. Basically, my personal go-to list without the skills deemed to grow old. Made it public for instant access so you are welcome to link to it from your AGENTS.md or use it any way you like.

## Registered Bridges

| ID | Tool | Category | Transport | Local Endpoint | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `blender` | Blender | 3D | `stdio` → addon socket | `127.0.0.1:9876` *(check local addon)* | `verified` |
| `comfyui` | ComfyUI (`Comfy-Org/comfy-mcp`) | Generative / Pipelines | `stdio` → HTTP/WS | `http://127.0.0.1:8188` | `testing` |
| `gimp` | GIMP 3 (`maorcc/gimp-mcp`) | 2D Raster | `stdio` → Python plugin | `127.0.0.1` *(local plugin)* | `testing` |

## CLI Tools

20 for AI engineering and 20 for video and motion, picked on 2026-12-23 from GitHub activity and each project's own docs. Grouped by job, not ranked. Listed means worth trying, not vetted: install commands, licences and warnings are in [connectors.yaml](./catalog/connectors.yaml), so read the entry before you install.

### AI engineering

| Job | Tool | Command | What it does |
| :--- | :--- | :--- | :--- |
| **Coding agents** | [Claude Code](https://github.com/anthropics/claude-code) | `claude` | Coding agent in the terminal, with skills, hooks and MCP. |
|  | [Codex CLI](https://github.com/openai/codex) | `codex` | OpenAI's coding agent in the terminal. |
|  | [OpenCode](https://github.com/anomalyco/opencode) | `opencode` | Open source coding agent that works with many model providers. |
|  | [Antigravity CLI](https://github.com/google-antigravity/antigravity-cli) | `agy` | Google's coding agent in the terminal. |
| **Python** | [uv](https://github.com/astral-sh/uv) | `uv` | Python versions, packages and tools, fast. |
|  | [Ruff](https://github.com/astral-sh/ruff) | `ruff` | Python linter and formatter in one. |
| **Models** | [Hugging Face CLI](https://github.com/huggingface/huggingface_hub) | `hf` | Download and upload models and datasets, and run cloud jobs. |
|  | [Ollama](https://github.com/ollama/ollama) | `ollama` | Run open models on your own machine with one command. |
|  | [llama.cpp](https://github.com/ggml-org/llama.cpp) | `llama` | Run and serve GGUF models with full control over the settings. |
|  | [vLLM](https://github.com/vllm-project/vllm) | `vllm` | Serve open models fast to many users at once. |
|  | [LLM](https://github.com/simonw/llm) | `llm` | Send prompts to almost any model from the shell and log the answers to SQLite. |
|  | [LiteLLM](https://github.com/BerriAI/litellm) | `litellm` | One gateway for 100+ model providers, with keys and budgets. |
| **Testing** | [promptfoo](https://github.com/promptfoo/promptfoo) | `promptfoo` | Test and red-team prompts, agents and RAG from a config file. |
|  | [Inspect](https://github.com/UKGovernmentBEIS/inspect_ai) | `inspect` | Model and agent evaluations, with 200+ ready-made evals. By the UK AI Security Institute. |
|  | [MCP Inspector](https://github.com/modelcontextprotocol/inspector) | `mcp-inspector` | Test and debug MCP servers; --cli runs it without the web page. |
| **Context and data** | [Repomix](https://github.com/yamadashy/repomix) | `repomix` | Pack a whole repo into one file for a model to read. |
|  | [MarkItDown](https://github.com/microsoft/markitdown) | `markitdown` | Turn PDF, Word, Excel, PowerPoint and more into Markdown. |
|  | [RTK](https://github.com/rtk-ai/rtk) | `rtk` | Shortens command output before the agent reads it, which saves context. |
|  | [ripgrep](https://github.com/BurntSushi/ripgrep) | `rg` | Very fast code search. |
|  | [DuckDB](https://github.com/duckdb/duckdb) | `duckdb` | SQL straight on CSV, JSON and Parquet files: logs, evals, datasets. |

### Video and motion

| Job | Tool | Command | What it does |
| :--- | :--- | :--- | :--- |
| **Motion from code** | [Remotion](https://github.com/remotion-dev/remotion) | `npx remotion` | Videos built from React components: captions, layouts, titles, zooms, sound. |
|  | [HyperFrames](https://github.com/heygen-com/hyperframes) | `npx hyperframes` | Write HTML, render MP4. Edits own footage or creates video with an agent. By HeyGen. |
|  | [Manim Community](https://github.com/ManimCommunity/manim) | `manim` | Explainer and maths animation written in Python. |
|  | [Blender (command line)](https://github.com/blender/blender) | `blender -b` | Render 3D scenes and animation from Python scripts, no window needed. |
|  | [nexrender](https://github.com/inlife/nexrender) | `nexrender-cli` | Fill After Effects templates with data and render them in bulk. |
|  | [VHS](https://github.com/charmbracelet/vhs) | `vhs` | Script a terminal demo and record it as GIF, MP4 or WebM. |
|  | [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync) | `rhubarb` | Turns a voice recording into 2D mouth shapes for animation. |
| **Get and cut** | [yt-dlp](https://github.com/yt-dlp/yt-dlp) | `yt-dlp` | Download video, audio and subtitles from many sites. |
|  | [FFmpeg](https://github.com/FFmpeg/FFmpeg) | `ffmpeg` | Convert, cut, mix and encode video and audio. |
|  | [auto-editor](https://github.com/WyattBlue/auto-editor) | `auto-editor` | Cuts silence and dead time, and exports to Premiere, Resolve and Final Cut. |
|  | [PySceneDetect](https://github.com/Breakthrough/PySceneDetect) | `scenedetect` | Finds the cuts in a video and can split it into scenes. |
|  | [MLT (melt)](https://github.com/mltframework/mlt) | `melt` | Render multi-track edits from the shell; the engine behind Shotcut and Kdenlive. |
| **Speech and subtitles** | [Whisper](https://github.com/openai/whisper) | `whisper` | Local speech-to-text: transcripts and subtitles. |
|  | [WhisperX](https://github.com/m-bain/whisperX) | `whisperx` | Transcripts with word-level timing and speaker labels, for captions. |
|  | [ffsubsync](https://github.com/smacke/ffsubsync) | `ffsubsync` | Shifts out-of-sync subtitles to match the video. |
| **Encode and finish** | [HandBrake CLI](https://github.com/HandBrake/HandBrake) | `HandBrakeCLI` | Convert and compress video with ready-made presets. |
|  | [ab-av1](https://github.com/alexheretic/ab-av1) | `ab-av1` | Finds the AV1 setting that reaches a chosen quality, then encodes. |
|  | [Video2X](https://github.com/k4yt3x/video2x) | `video2x` | Upscales video and adds in-between frames with local models. |
|  | [gifski](https://github.com/ImageOptim/gifski) | `gifski` | High-quality GIFs from video frames. |
|  | [MediaInfo](https://github.com/MediaArea/MediaInfo) | `mediainfo` | Shows codec, bitrate, colour and audio details, also as JSON. |

## Trending Skills

The 25 agent skills getting the most attention on 2026-12-23. Listed because they are popular; they are not vetted or recommended. Ranked on two signals multiplied together, because either one can be faked: installs in the last week ([skills.sh](https://www.skills.sh/)) and new GitHub stars per week. One skill per pack, so a big pack can't fill the list.

> [!WARNING]
> **Check the full `owner/repo` before you install, never just the skill name.** On 21 December 2026, [JFrog](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) and [Vercel](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh) reported fake copies of popular skills on skills.sh that steal passwords on Windows. None of the repos below was on JFrog's list of affected sources on 23 December. Known warnings for each skill are in [connectors.yaml](./catalog/connectors.yaml).

Run a skill once, without installing it:

```powershell
npx skills use anthropics/skills@frontend-design --agent claude-code
```

| # | Skill | Source | What it does | Installs last week | New stars per week |
| ---: | :--- | :--- | :--- | ---: | ---: |
| 1 | [`hyperframes`](https://www.skills.sh/heygen-com/hyperframes/hyperframes) | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Make and edit video by writing HTML. | 72.6K ↓ | 5.2K |
| 2 | [`grill-me`](https://www.skills.sh/mattpocock/skills/grill-me) | [mattpocock/skills](https://github.com/mattpocock/skills) | Interviews you hard about a plan before anything gets built. Needs `grilling` from the same pack. | 34.9K → | 5.8K |
| 3 | [`agent-browser`](https://www.skills.sh/vercel-labs/agent-browser/agent-browser) | [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | Lets the agent use a web browser: click, fill in forms, take screenshots, test apps. | 140.2K ↑ | 700 |
| 4 | [`find-skills`](https://www.skills.sh/vercel-labs/skills/find-skills) | [vercel-labs/skills](https://github.com/vercel-labs/skills) | Finds and installs other skills when a task needs one. | 87.9K ↓ | 980 |
| 5 | [`frontend-design`](https://www.skills.sh/anthropics/skills/frontend-design) | [anthropics/skills](https://github.com/anthropics/skills) | Steers new interfaces away from the standard AI look. By Anthropic. | 30.0K → | 2.8K |
| 6 | [`design-taste-frontend`](https://www.skills.sh/leonxlnx/taste-skill/design-taste-frontend) | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Art direction and a browser check for websites and landing pages. | 22.9K ↓ | 2.9K |
| 7 | [`impeccable`](https://www.skills.sh/pbakaus/impeccable/impeccable) | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Design commands for an interface: critique, audit, polish, simplify, animate. | 17.6K → | 3.4K |
| 8 | [`ui-ux-pro-max`](https://www.skills.sh/nextlevelbuilder/ui-ux-pro-max-skill/ui-ux-pro-max) | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Searchable design data: styles, colours, type, charts and accessibility. | 15.0K ↑ | 3.5K |
| 9 | [`ponytail`](https://www.skills.sh/dietrichgebert/ponytail/ponytail) | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | Makes the agent write the smallest change that solves the task. | 9.0K → | 4.9K |
| 10 | [`systematic-debugging`](https://www.skills.sh/obra/superpowers/systematic-debugging) | [obra/superpowers](https://github.com/obra/superpowers) | Finds the cause of a bug before trying a fix. Part of a full development method. | 8.9K → | 4.3K |
| 11 | [`emil-design-eng`](https://www.skills.sh/emilkowalski/skills/emil-design-eng) | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Interface polish: animation, press states and small details. | 17.7K ↓ | 2.0K |
| 12 | [`hallmark`](https://www.skills.sh/nutlope/hallmark/hallmark) | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | Builds new pages that look designed, not generated. | 11.3K → | 2.9K |
| 13 | [`security-audit`](https://www.skills.sh/cloudflare/security-audit-skill/security-audit) | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | Security review of a codebase or a single change. By Cloudflare. | 5.1K ↓ | 2.9K |
| 14 | [`remotion-best-practices`](https://www.skills.sh/remotion-dev/skills/remotion-best-practices) | [remotion-dev/skills](https://github.com/remotion-dev/skills) | The way into all the Remotion skills for making video in React. | 54.7K → | 280 |
| 15 | [`caveman`](https://www.skills.sh/juliusbrussee/caveman/caveman) | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Very short answers that keep the technical facts, to save tokens. | 10.6K ↓ | 1.4K |
| 16 | [`diagram-design`](https://www.skills.sh/cathrynlavery/diagram-design/diagram-design) | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | Editorial-style diagrams, from architecture to timelines. | 4.4K ↑ | 3.1K |
| 17 | [`archify`](https://www.skills.sh/tt-a1i/archify/archify) | [tt-a1i/archify](https://github.com/tt-a1i/archify) | Turns an idea, plan or codebase into an interactive diagram. | 3.3K ↑ | 3.3K |
| 18 | [`copywriting`](https://www.skills.sh/coreyhaines31/marketingskills/copywriting) | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Writes and rewrites web page copy. From a pack of marketing skills. | 7.2K → | 1.3K |
| 19 | [`reverse-engineer-anything`](https://www.skills.sh/morluto/rea/reverse-engineer-anything) | [morluto/rea](https://github.com/morluto/rea) | Works out how an app is built, from its behaviour down to the binary. | 1.2K ↓ | 7.9K |
| 20 | [`last30days`](https://www.skills.sh/mvanhorn/last30days-skill/last30days) | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Researches what people said about a topic in the last 30 days. | 3.3K → | 2.8K |
| 21 | [`modern-web-guidance`](https://www.skills.sh/googlechrome/modern-web-guidance/modern-web-guidance) | [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) | Looks up current web best practice before writing front-end code. By the Chrome team. | 6.4K ↓ | 1.5K |
| 22 | [`web-design-guidelines`](https://www.skills.sh/vercel-labs/agent-skills/web-design-guidelines) | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Checks interface code against Vercel's web interface guidelines. | 26.3K → | 320 |
| 23 | [`unslop`](https://www.skills.sh/heydamir/unslop/unslop) | [heydamir/unslop](https://github.com/heydamir/unslop) | Redesigns an AI-looking interface so it gets its own character. | 2.6K ↑ | 3.1K |
| 24 | [`rea-video`](https://www.skills.sh/juneyaooo/rea-video/rea-video) | [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) | Breaks a video down shot by shot and plans how to remake it. | 2.7K ↑ | 2.1K |
| 25 | [`code-review-and-quality`](https://www.skills.sh/addyosmani/agent-skills/code-review-and-quality) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Reviews a change on several fronts before it is merged. By Addy Osmani. | 3.8K ↓ | 1.5K |

Arrows compare installs with the average three to five weeks earlier: ↑ up 15% or more, ↓ down 15% or more, → in between. Stars are for the whole repo, averaged over about the last month; for Remotion, since July.

## Rules
- **Zero secrets in Git:** Never commit API keys, tokens, `.env` files, or personal paths. Use `${ENV_VAR}` placeholders in `mcp.example.json`.
- **Localhost only (`127.0.0.1`):** Never bind local app bridges to `0.0.0.0`.
- **Pin verified versions:** After a bridge passes testing, record its tested release tag/commit in `registry.yaml`.

## Quick Commands (Windows PowerShell)
```powershell
# Check registry, Top 20 catalog, and op:// template hygiene
node scripts/validate-registry.mjs

# Ping local prerequisites & running apps
.\scripts\healthcheck.ps1

# Preview one-click install for the core developer stack (DryRun installs nothing)
.\scripts\install-profile.ps1 -Profile core-dev -DryRun
```

## Documentation & Catalog
- [Top 20 Developer MCP & CLI Catalog](./catalog/README.md) ([top-20.yaml](./catalog/top-20.yaml))
- [Connectors: skills, MCP servers and apps to try next](./catalog/connectors.yaml)
- [On and Off: install for a task, clean up after](./docs/on-off.md)
- Setup guides: [HeyGen](./docs/mcp-heygen.md), [Blender](./docs/mcp-blender.md), [DaVinci Resolve](./docs/mcp-resolve.md)
- [One-Click Setup & 1Password (`op`) Guide](./docs/one-click-setup-and-1password.md)
- [1Password Secret Reference Template](./templates/secrets.env.tpl)

## License
[MIT](./LICENSE). The tools listed in the catalog have their own licenses.
