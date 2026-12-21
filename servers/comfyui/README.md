# ComfyUI MCP (`Comfy-Org/comfy-mcp`)

- **Upstream:** https://github.com/Comfy-Org/comfy-mcp
- **Status:** `testing`
- **Local endpoint:** `http://127.0.0.1:8188`

## Setup (Windows)
1. Ensure `uv` is installed (`pip install uv`).
2. Start your local **ComfyUI** server and confirm `http://127.0.0.1:8188` responds.
3. Add [mcp.example.json](./mcp.example.json) to your MCP client's config file (`mcp_config.json` / `claude_desktop_config.json`).

## Smoke Test
- Ask your coding client to list available ComfyUI nodes/models, then execute one small existing workflow and verify the output image is created.
