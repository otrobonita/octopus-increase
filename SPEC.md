# Kravspecifikation: Octopus Increase (`octopus-increase`)

> **Status:** Utkast v0.1 Â· **Syfte:** Ett samlat, versionshanterat register Ã¶ver betrodda **MCP-bryggor (Local App Bridges)** och externa verktygskopplingar som anvÃ¤nds frÃ¥n kodklienter (t.ex. Antigravity, Claude Code, Claude Desktop, Cursor).

---

## 1. Terminologi (vad kopplingarna kallas)

| Begrepp | Betydelse | Exempel |
| :--- | :--- | :--- |
| **Local MCP Bridge / App Bridge** | En MCP-server som styr ett kÃ¶rande lokalt desktop-program via `localhost` (HTTP, WebSocket eller TCP-socket). | `gimp-mcp`, `comfy-mcp`, `blender-mcp` |
| **Sidecar / Host Plugin** | TillÃ¤gget inne i sjÃ¤lva desktop-programmet som lyssnar pÃ¥ kommandon frÃ¥n bryggan och utfÃ¶r Ã¥tgÃ¤rder i appen. | GIMP Python-plugin, Blender-addon |
| **Transport: `stdio` vs `Streamable HTTP`** | Hur kodklienten pratar med MCP-servern: lokalt som underprocess (`stdio`, vanligast pÃ¥ egen dator) eller Ã¶ver nÃ¤tverk (`Streamable HTTP` / `SSE`). | `uvx comfy-mcp` (`stdio`) â†’ ComfyUI (`127.0.0.1:8188`) |
| **MCP Registry / Tool Catalog** | Ett kurerat register Ã¶ver godkÃ¤nda servrar, deras portar, konfigurationer, status och hÃ¤lsokontroller. | Detta repo (`octopus-increase`) |

---

## 2. FÃ¶reslagen repo-struktur

```text
octopus-increase/
â”œâ”€â”€ README.md                    # Ã–versikt + snabb tabell Ã¶ver aktiva bryggor och portar
â”œâ”€â”€ registry.yaml                # MaskinlÃ¤sbar katalog (enda kÃ¤llan till sanning)
â”œâ”€â”€ servers/
â”‚   â”œâ”€â”€ blender/
â”‚   â”‚   â”œâ”€â”€ README.md            # Vad den gÃ¶r, begrÃ¤nsningar, kÃ¤nda buggar
â”‚   â”‚   â””â”€â”€ mcp.example.json     # Konfigmall (inga hemligheter!)
â”‚   â”œâ”€â”€ gimp/
â”‚   â”‚   â”œâ”€â”€ README.md
â”‚   â”‚   â””â”€â”€ mcp.example.json
â”‚   â””â”€â”€ comfyui/
â”‚       â”œâ”€â”€ README.md
â”‚       â””â”€â”€ mcp.example.json
â”œâ”€â”€ scripts/
â”‚   â”œâ”€â”€ validate-registry.mjs    # Kollar schema, unika portar, inga hemligheter
â”‚   â””â”€â”€ healthcheck.ps1          # Pingar lokala host-appar (t.ex. ComfyUI :8188)
â””â”€â”€ docs/
    â””â”€â”€ system-map.html          # (Valfritt) A3-systemkarta Ã¶ver alla aktiva bryggor
```

---

## 3. Funktionella krav (FR)

- **FR-01 â€” En enda katalog (`registry.yaml`):** Varje brygga registreras med `id`, `name`, `category` (`image`, `3d`, `generative`, `design`, `data`), `transport` (`stdio` | `http`), `upstream_repo`, `pinned_version`, `local_port`, `clients_tested`, `status` (`verified` | `testing` | `deprecated`), och `last_verified` (`YYYY-MM-DD`).
- **FR-02 â€” Portregister utan krockar:** Registret dokumenterar och validerar att inga tvÃ¥ lokala bryggor anvÃ¤nder samma `127.0.0.1`-port.
- **FR-03 â€” Kopierbara konfigmallar:** Varje servermapp har en `mcp.example.json` som fungerar rakt av i standard-MCP-klienter (`mcpServers`), med tydliga `env`-platshÃ¥llare.
- **FR-04 â€” Installations- & avinstallationssteg:** Varje `servers/<id>/README.md` innehÃ¥ller fÃ¶rkrav (OS, appversion, `uv`/`node`), exakt installationskommando, hur host-appen startas och ett 1-minuts **smoke test**.
- **FR-05 â€” Enkel hÃ¤lsokontroll:** Ett lokalt skript (`scripts/healthcheck.ps1`) visar vilka registrerade host-appar som svarar just nu.

---

## 4. Icke-funktionella krav & sÃ¤kerhet (NFR)

- **NFR-01 â€” Noll hemligheter i Git:** Inga API-nycklar, tokens, personliga e-postadresser eller riktiga anvÃ¤ndarsÃ¶kvÃ¤gar fÃ¥r committas. AnvÃ¤nd alltid miljÃ¶variabler (`${ENV_VAR}`) eller uppenbara platshÃ¥llare.
- **NFR-02 â€” Endast `127.0.0.1`:** Lokala app-bryggor fÃ¥r **aldrig** bindas till `0.0.0.0` (exponeras pÃ¥ lokala nÃ¤tverket) utan uttryckligt beslut.
- **NFR-03 â€” Pinning av versioner:** Undvik blinda `@latest` i verifierade konfigurationer â€” lÃ¥s till en testad release-tagg eller commit efter att du verifierat bryggan.
- **NFR-04 â€” Snabb avstÃ¤ngning:** Varje brygga ska kunna kopplas ur i klientens MCP-konfig utan att pÃ¥verka hur desktop-programmet anvÃ¤nds manuellt.
- **NFR-05 â€” Skilt frÃ¥n Alignerr/kundrepon:** Detta repo Ã¤r en helt egen privat/personlig verktygskatalog under `E:\development\octopus-increase\` â€” aldrig inblandat i Alignerr-arbetsytor.

---

## 5. Initiala poster & installationsanvisningar (Windows)

### FÃ¶rkrav (gemensamt)
Installera **`uv`** (om du inte redan har det) i PowerShell:
```powershell
pip install uv
uv --version
```

---

### A. ComfyUI (`Comfy-Org/comfy-mcp`)
- **Typ:** Local MCP Bridge (`stdio` â†’ ComfyUI HTTP/WS pÃ¥ `http://127.0.0.1:8188`)
- **Repo:** `https://github.com/Comfy-Org/comfy-mcp`
- **Status:** `testing` *(testas ikvÃ¤ll)*

**Installation & konfig:**
1. Starta **ComfyUI** lokalt som vanligt och verifiera att grÃ¤nssnittet svarar pÃ¥ `http://127.0.0.1:8188`.
2. LÃ¤gg till i din MCP-klients konfigfil (`mcp_config.json` / `claude_desktop_config.json`):
   ```json
   {
     "mcpServers": {
       "comfy-mcp": {
         "command": "uvx",
         "args": ["comfy-mcp"],
         "env": {
           "COMFY_URL": "http://127.0.0.1:8188"
         }
       }
     }
   }
   ```
   *(Alternativt lokalt: `git clone https://github.com/Comfy-Org/comfy-mcp.git` â†’ `uv sync`.)*
3. **Smoke test:** Be din kodklient lista tillgÃ¤ngliga ComfyUI-noder eller kÃ¶ra ett enkelt befintligt workflow och bekrÃ¤fta att bilden genereras.

---

### B. GIMP 3 (`maorcc/gimp-mcp`)
- **Typ:** Local MCP Bridge (`stdio` â†’ GIMP 3 Python sidecar-plugin)
- **Repo:** `https://github.com/maorcc/gimp-mcp`
- **FÃ¶rkrav:** **GIMP 3.2+** *(fristÃ¥ende installation frÃ¥n gimp.org rekommenderas; Microsoft Store-versionen kan strula med sÃ¶kvÃ¤gar).*
- **Status:** `testing` *(testas ikvÃ¤ll)*

**Installation & konfig:**
1. Starta GIMP 3 **en gÃ¥ng** sÃ¥ config-mappen skapas, stÃ¤ng sedan GIMP.
2. Installera GIMP-pluginet via `uvx` i PowerShell:
   ```powershell
   uvx gimp-mcp-plugin@latest install-plugin
   ```
   *(Alternativt klona `https://github.com/maorcc/gimp-mcp.git` och kÃ¶r `uv sync`.)*
3. LÃ¤gg till i din MCP-klients konfigfil:
   ```json
   {
     "mcpServers": {
       "gimp-mcp": {
         "command": "uvx",
         "args": ["--from", "git+https://github.com/maorcc/gimp-mcp", "gimp-mcp"]
       }
     }
   }
   ```
4. Ã–ppna **GIMP 3** â†’ skapa en tom bild â†’ gÃ¥ till **Tools â†’ MCP â†’ Start MCP Server**.
5. **Smoke test:** Be din kodklient hÃ¤mta en snapshot av bilden, lÃ¤gga till ett nytt lager med en enkel form/text, justera kontrast och hÃ¤mta en ny snapshot fÃ¶r att verifiera att den visuella feedback-loopen fungerar.

---

### C. Blender (`blender-mcp`) *(referenspost)*
- **Status:** `verified` *(din befintliga referens â€” dokumenteras som mall nÃ¤r repot skapas).*

---

## 6. Testplan fÃ¶r ikvÃ¤ll (~30 min)

- [ ] **Steg 1 (5 min):** Kontrollera `uv --version`, att ComfyUI svarar pÃ¥ `http://127.0.0.1:8188`, och vilken exakt GIMP-version du har (mÃ¥ste vara 3.x).
- [ ] **Steg 2 (10 min):** Koppla **`comfy-mcp`** i en MCP-klient och kÃ¶r ett enkelt smoke test (lista noder/modeller + 1 snabb kÃ¶rning).
- [ ] **Steg 3 (10 min):** Installera **`gimp-mcp`**-pluginet, starta MCP-servern i GIMP 3 och testa en 2-stegs visuell edit-loop med snapshot.
- [ ] **Steg 4 (5 min):** Anteckna vad som fungerade/strulade och lÃ¥s versionerna â€” sedan skapar vi `E:\development\octopus-increase\` med de som faktiskt klarade testet!

