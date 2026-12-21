# Octopus Increase

A personal, version-controlled **MCP Registry (Local App Bridge Catalog)** — giving coding clients more arms by documenting trusted, verified local MCP bridges, their ports, setup instructions, and config templates.

## Registered Bridges

| ID | Tool | Category | Transport | Local Endpoint | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `blender` | Blender | 3D | `stdio` → addon socket | `127.0.0.1:9876` *(check local addon)* | `verified` |
| `comfyui` | ComfyUI (`Comfy-Org/comfy-mcp`) | Generative / Pipelines | `stdio` → HTTP/WS | `http://127.0.0.1:8188` | `testing` |
| `gimp` | GIMP 3 (`maorcc/gimp-mcp`) | 2D Raster | `stdio` → Python plugin | `127.0.0.1` *(local plugin)* | `testing` |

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
- [One-Click Setup & 1Password (`op`) Guide](./docs/one-click-setup-and-1password.md)
- [1Password Secret Reference Template](./templates/secrets.env.tpl)
- [Requirements Specification](./SPEC.md)
