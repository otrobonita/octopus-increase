# Getting Started: DaVinci Resolve MCP (Windows)

Control DaVinci Resolve from Claude Desktop and Claude Code via [davinci-resolve-mcp](https://github.com/samuelgursky/davinci-resolve-mcp).

> **For agents:** Run step 1 and report what's present and what's missing before changing anything. Always dry-run before the real install, and only configure the clients the user names. If you can't run commands on the user's machine, give one step at a time and ask the user to paste back the output. Don't hardcode paths from this doc: derive them on the target machine as shown.

## Prerequisites

- **DaVinci Resolve Studio.** External scripting is Studio-only, and Free 21.1+ has dropped Python scripting entirely.
- Python 3.12 from python.org (avoid brand-new versions such as 3.14 and uv-managed standalone Pythons)
- Node.js / npm (for the optional advanced server deps)
- In Resolve: **Preferences → System → General → External scripting using → Local**, then restart Resolve.

## 1. Check what's there (read-only)

```powershell
(Get-Item "C:\Program Files\Blackmagic Design\DaVinci Resolve\Resolve.exe").VersionInfo.ProductVersion
Test-Path "$env:PROGRAMDATA\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Modules\DaVinciResolveScript.py"
Test-Path "C:\Program Files\Blackmagic Design\DaVinci Resolve\fusionscript.dll"
py -0p                        # which Pythons exist; * marks the default
claude mcp list               # any existing resolve entry?
```

## 2. Clone and preview

Keep the clone somewhere permanent: the configs point straight into it.

```powershell
cd <your dev folder>
git clone https://github.com/samuelgursky/davinci-resolve-mcp.git
cd davinci-resolve-mcp
py -3.12 install.py --dry-run --clients claude-desktop,claude-code
```

Use `py -3.12` explicitly, so the venv isn't built from your default Python.

In the dry run, check:
- The Claude Desktop path. For the Store version it's `...\Packages\Claude_*\LocalCache\Roaming\Claude\claude_desktop_config.json`.
- `command` → `...\davinci-resolve-mcp\venv\Scripts\python.exe`
- `args` → `src\server.py` (the compound server, 34 tools; avoid `--full`, which has 341)
- `PYTHONHOME` pointing at the **venv** in a dry run is expected, since the venv doesn't exist yet. Verify it after the real run.

## 3. Install: Claude Desktop via installer

Quit Claude Desktop from the tray first.

```powershell
py -3.12 install.py --clients claude-desktop --update-policy notify
```

Verify that `PYTHONHOME` now points to the base Python, not the venv:

```powershell
Select-String -Path "$env:LOCALAPPDATA\Packages\Claude_*\LocalCache\Roaming\Claude\claude_desktop_config.json" -Pattern "PYTHONHOME"
& .\venv\Scripts\python.exe -c "import sys; print(sys.base_prefix)"   # should match
```

## 4. Install: Claude Code at user scope (by hand)

The installer's `claude-code` client writes a project-scoped `.mcp.json` in the repo, so the server would only work in that folder. Add it at user scope instead, using the same values as the Desktop config. Run this from inside the repo folder, so every path is derived on this machine:

```powershell
$repo = (Resolve-Path .).Path
$base = & "$repo\venv\Scripts\python.exe" -c "import sys; print(sys.base_prefix)"
$api  = "$env:PROGRAMDATA\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting"
claude mcp add --scope user davinci-resolve `
  -e "RESOLVE_SCRIPT_API=$api" `
  -e "RESOLVE_SCRIPT_LIB=C:\Program Files\Blackmagic Design\DaVinci Resolve\fusionscript.dll" `
  -e "PYTHONPATH=$api\Modules" `
  -e "PYTHONHOME=$base" `
  -- "$repo\venv\Scripts\python.exe" "$repo\src\server.py"
```

## 5. Verify

1. Start Resolve and open a project.
2. `claude mcp list` should show `davinci-resolve … √ Connected`.
3. Restart Claude Desktop (tray → Quit, reopen).
4. Start read-only: *"Which timelines are in the open project, and how long are they?"*

## Gotchas

- Don't move or delete the repo folder or the base Python. Both configs depend on them.
- Updates: with `notify` you get a notice. Apply with `py -3.12 install.py --update-now`.
- Optional advanced-server deps: `npm install --omit=dev --include=optional --prefix resolve-advanced`.
- Remove from Claude Code: `claude mcp remove davinci-resolve --scope user`.
