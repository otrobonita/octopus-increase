# One-Click Setup & 1Password (`op`) Integration Guide (Windows)

## 1. The Goal: Zero Plaintext Secrets & One-Unlock Auth
Instead of pasting API keys into `mcp_config.json` or logging into 10 different CLIs every week, **Octopus Increase** separates:
1. **Committed templates** ([templates/secrets.env.tpl](../templates/secrets.env.tpl)) containing only `op://Vault/Item/field` references (safe to commit in Git!).
2. **Runtime secret injection** via **1Password CLI (`op run`)** + **Windows Hello** (unlocks in memory strictly for the child process, never touches disk).

---

## 2. Important Windows PowerShell Limitation
- **1Password Shell Plugins (`op plugin init gh`) do NOT natively support Windows PowerShell** (they support Bash/Zsh/sh/fish on macOS/Linux/WSL2).
- **What DOES work natively on Windows PowerShell:**
  1. **`op run --env-file=... -- <command>`** (recommended — wraps any CLI or MCP server cleanly).
  2. **`op read "op://..."`** (for single-variable PowerShell helpers).
  3. **1Password Desktop App → Settings → Developer → *Integrate with 1Password CLI*** (enables **Windows Hello** biometric/PIN unlock).

---

## 3. One-Click Profile Installer (Safe Dry-Run First)
Always preview before installing:
```powershell
# Preview core developer stack (installs nothing)
.\scripts\install-profile.ps1 -Profile core-dev -DryRun

# Actually install 1Password CLI + core developer CLIs
.\scripts\install-profile.ps1 -Profile core-dev -Include1Password
```

---

## 4. Two Auth Worlds: OAuth vs. API Tokens

| Auth Type | Examples | How to Handle Cleanly |
| :--- | :--- | :--- |
| **Token-based CLIs & `stdio` MCPs** | `GITHUB_TOKEN`, `VERCEL_TOKEN`, `SUPABASE_ACCESS_TOKEN`, `STRIPE_API_KEY`, `CLOUDFLARE_API_TOKEN`, `NEON_API_KEY`, `NOTION_TOKEN`, `SENTRY_AUTH_TOKEN` | Store in a dedicated 1Password vault (e.g. `Development`), reference in `templates/secrets.env.tpl`, and launch via `scripts/run-with-1password.ps1`. |
| **Browser OAuth CLIs & Remote HTTP MCPs** | `firebase login`, `gcloud auth login`, remote MCP endpoints (`https://mcp.vercel.com`, `https://mcp.linear.app/mcp`) | Sign in once via browser OAuth; tokens refresh inside the vendor's/client's own encrypted credential store (no `op://` needed). |

---

## 5. Launching an MCP Server with 1Password (`mcp_config.json`)
Copy `templates/secrets.env.tpl` → `.env.op` (gitignored if you customize vault names) and wrap your MCP server command:

```json
{
  "mcpServers": {
    "github-stdio-example": {
      "command": "powershell.exe",
      "args": [
        "-NoProfile",
        "-File",
        "E:/development/octopus-increase/scripts/run-with-1password.ps1",
        "-EnvFile",
        "E:/development/octopus-increase/templates/secrets.env.tpl",
        "--",
        "npx", "-y", "@modelcontextprotocol/server-github"
      ]
    }
  }
}
```

### Avoiding Multiple Windows Hello Popups on Client Boot
When an AI client starts 5 MCP servers simultaneously, Windows Hello may prompt once per server. Two fixes:
1. Keep only **3–5 MCP servers** enabled per workspace.
2. For unattended/frequent reloads, create a scoped **1Password Service Account** token (`ops_...`) with read-only access to your `Development` vault and store it in your Windows User Environment Variable `OP_SERVICE_ACCOUNT_TOKEN` (never in any file or repo!).
