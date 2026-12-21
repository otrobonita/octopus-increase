<#
.SYNOPSIS
  Launches any CLI or MCP server with secrets injected in memory via 1Password CLI (`op run`).
.EXAMPLE
  .\scripts\run-with-1password.ps1 -EnvFile .\templates\secrets.env.tpl -- npx -y @modelcontextprotocol/server-github
#>
param(
  [Parameter(Mandatory = $true)]
  [string]$EnvFile,
  [Parameter(ValueFromRemainingArguments = $true)]
  [string[]]$CommandArgs
)

$ErrorActionPreference = 'Stop'

if (-not (Get-Command op -ErrorAction SilentlyContinue)) {
  [Console]::Error.WriteLine("ERROR: 1Password CLI (op) not found. Install via: winget install -e --id AgileBits.1Password.CLI")
  exit 1
}

if (-not (Test-Path $EnvFile)) {
  [Console]::Error.WriteLine("ERROR: Env template file not found: $EnvFile")
  exit 1
}

if (-not $CommandArgs -or $CommandArgs.Count -eq 0) {
  [Console]::Error.WriteLine("ERROR: Provide a command to run after '--'.")
  exit 1
}

# Strip leading '--' if passed by caller
if ($CommandArgs[0] -eq '--') {
  $CommandArgs = $CommandArgs[1..($CommandArgs.Count - 1)]
}

& op run --env-file="$EnvFile" -- @CommandArgs
exit $LASTEXITCODE
