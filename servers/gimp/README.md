# GIMP 3 MCP (`maorcc/gimp-mcp`)

- **Upstream:** https://github.com/maorcc/gimp-mcp
- **Status:** `testing`
- **Prerequisite:** **GIMP 3.2+** (standalone install from gimp.org recommended; Microsoft Store builds can have path issues) and `uv` (`pip install uv`).

## Setup (Windows)
1. Launch **GIMP 3** once so its config directory is created, then close GIMP.
2. Install the GIMP plugin via `uvx`:
   ```powershell
   uvx gimp-mcp-plugin@latest install-plugin
   ```
3. Add [mcp.example.json](./mcp.example.json) to your MCP client's config file.
4. Open **GIMP 3**, create/open an image, and go to **Tools → MCP → Start MCP Server**.

## Smoke Test
- Ask your coding client to take a snapshot (`get_state_snapshot`), add a new layer with simple text/shape, adjust contrast, and take a second snapshot to confirm the visual feedback loop works.
