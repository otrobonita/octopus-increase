<#
.SYNOPSIS
  One-click profile installer for Octopus Increase (Windows PowerShell 5.1+ compatible).
.EXAMPLE
  .\scripts\install-profile.ps1 -Profile core-dev -DryRun
  .\scripts\install-profile.ps1 -Profile core-dev -Include1Password
#>
param(
  [ValidateSet('core-dev', 'cloud-deploy', 'data-backend', 'product-design', 'testing-docs', 'infra', 'full')]
  [string]$Profile = 'core-dev',
  [string[]]$Tools = @(),
  [switch]$Include1Password,
  [switch]$DryRun
)

$ErrorActionPreference = 'Stop'
$catalogPath = Join-Path (Split-Path $PSScriptRoot -Parent) 'catalog\top-20.yaml'
if (-not (Test-Path $catalogPath)) {
  throw "Catalog not found at $catalogPath"
}

# Parse top-20.yaml using Node (zero external PowerShell YAML module needed)
$env:OCTOPUS_CATALOG_PATH = $catalogPath
$nodeScript = @'
const fs = require('fs');
const text = fs.readFileSync(process.env.OCTOPUS_CATALOG_PATH, 'utf8');
const toolsPart = text.split(/\r?\ntools:\r?\n/)[1] || '';
const blocks = toolsPart.split(/\r?\n\s*-\s+id:\s*/).filter(Boolean).map((b, i) => i === 0 ? b.replace(/^\s*-\s+id:\s*/, '') : b);
const items = blocks.map(b => {
  const id = b.split(/\r?\n/)[0].trim();
  const get = (k) => { const m = b.match(new RegExp(k + ':\\s*(.*)')); return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : ''; };
  const profRaw = (b.match(/profiles:\s*\[([^\]]*)\]/) || [,''])[1];
  const profiles = profRaw.split(',').map(s => s.trim()).filter(Boolean);
  return { id, name: get('name'), profiles, install: get('install_windows'), login: get('login_cmd'), mcp: get('mcp_server') };
});
console.log(JSON.stringify(items));
'@
$allTools = ($nodeScript | node) | ConvertFrom-Json

$selected = if ($Tools.Count -gt 0) {
  $allTools | Where-Object { $Tools -contains $_.id }
} else {
  $allTools | Where-Object { $_.profiles -contains $Profile }
}

$commands = New-Object System.Collections.Generic.List[object]

if ($Include1Password) {
  $commands.Add([pscustomobject]@{
    Name = '1Password CLI (bootstrap)'
    Cmd  = 'winget install -e --id AgileBits.1Password.CLI --accept-source-agreements --accept-package-agreements'
  })
}

foreach ($t in $selected) {
  if ($t.install) {
    $commands.Add([pscustomobject]@{ Name = $t.name; Cmd = $t.install })
  } else {
    Write-Host "[SKIP-INSTALL] $($t.name) (remote MCP only: $($t.mcp))" -ForegroundColor DarkGray
  }
}

Write-Host "`n=== Octopus Increase Installer | Profile: $Profile | DryRun: $DryRun | Commands: $($commands.Count) ===" -ForegroundColor Cyan

foreach ($entry in $commands) {
  Write-Host "`n-> $($entry.Name)" -ForegroundColor Yellow
  Write-Host "   $($entry.Cmd)" -ForegroundColor Gray
  if (-not $DryRun) {
    Invoke-Expression $entry.Cmd
    if ($LASTEXITCODE -and $LASTEXITCODE -ne 0) {
      Write-Host "   [WARN] Command exited with code $LASTEXITCODE (continuing)" -ForegroundColor Red
    }
  }
}

Write-Host "`n=== Next: Optional Login Commands (or inject tokens via 1Password op run) ===" -ForegroundColor Cyan
foreach ($t in $selected) {
  if ($t.login) {
    Write-Host "  $($t.name): $($t.login)"
  }
}
