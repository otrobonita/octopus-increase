# Getting Started: MCP for Blender (Windows)

Control Blender from Claude Desktop and Claude Code via [MCP for Blender](https://github.com/ahujasid/mcp-for-blender).

> **For agents:** Run step 1 and report what's present and what's missing before changing anything. Always dry-run before the real install, and only configure the clients the user names. If you can't run commands on the user's machine, give one step at a time and ask the user to paste back the output.

Two parts, both required:
- **MCP server**: the `mcp-for-blender` Python package, launched by the AI app via `uvx`.
- **Blender addon**: runs inside Blender and listens on `localhost:9876`.

## Prerequisites

- Blender 3.0+ (tested with 5.3)
- uv. Prefer the official installer: `winget install --id=astral-sh.uv -e`

## 1. Check what's there (read-only)

```powershell
uvx --version
claude mcp list                        # look for an existing "blender" entry
uvx mcp-for-blender addon-paths        # lists addon folders and any existing install
```

If `addon-paths` reports **no folders** or `(missing)`, Blender has never been launched. Start it once, then quit.

If an existing config runs the old `blender-mcp` package, switch it to `mcp-for-blender`.

## 2. Preview, then install

Close **Blender** (so the addon gets enabled automatically) and quit **Claude Desktop** from the system tray.

```powershell
uvx mcp-for-blender setup --dry-run
uvx mcp-for-blender setup
```

At `Configure which?`, **type the numbers** (e.g. `1 2` for Claude Desktop + Claude Code). Pressing Enter configures *every* MCP client it finds.

Setup writes the full path to `uvx.exe` into the configs (GUI apps don't inherit the terminal PATH) and handles the Store/MSIX Claude Desktop config path.

Only the server or only the addon missing:

```powershell
uvx mcp-for-blender setup --skip-addon    # server only
uvx mcp-for-blender install-addon         # addon only
uvx mcp-for-blender@latest update         # both present: update
```

## 3. Finish and verify

1. Restart Claude Desktop (tray → Quit, reopen). Start a new Claude Code session.
2. Open Blender, press **N** in the 3D viewport, open **MCP for Blender**, and check that the server is running.
3. `claude mcp list` should show `blender … √ Connected`.
4. Test with: *"Make a scene with a ground plane, a red cube and a sun light."*

## Gotchas

- **Connect one AI app to Blender at a time.**
- If the addon wasn't enabled (Blender was open during setup): Edit → Preferences → Add-ons → search "MCP for Blender" → tick it.
- `claude mcp get blender` shows which `uvx.exe` is used. If it lives under a Python install (pip-installed uv), removing that Python breaks the server. Rerun setup after fixing PATH.
- Claude can run arbitrary Python in Blender. Save often.
- Remove from Claude Code: `claude mcp remove blender`.

Troubleshooting: https://www.mcp-for-blender.com/docs/installation
