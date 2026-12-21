// Validates Octopus Increase registry.yaml, catalog/top-20.yaml, and templates/secrets.env.tpl hygiene.
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const root = process.cwd();
let errors = 0;

// 1. Validate registry.yaml (installed local bridges)
const yaml = readFileSync(join(root, 'registry.yaml'), 'utf8');
const blocks = yaml.split(/\r?\n\s*-\s+id:\s*/).slice(1);
if (blocks.length === 0) { console.error('FAIL: no bridges found in registry.yaml'); errors++; }

const ids = new Set();
const ports = new Map();
for (const b of blocks) {
  const id = b.split(/\r?\n/)[0].trim();
  const portMatch = b.match(/local_port:\s*(\d+)/);
  const hostMatch = b.match(/bind_host:\s*([^\s#]+)/);
  const port = portMatch ? Number(portMatch[1]) : null;
  const host = hostMatch ? hostMatch[1].trim() : '';

  if (ids.has(id)) { console.error(`FAIL: duplicate bridge id "${id}"`); errors++; }
  ids.add(id);

  if (port !== null) {
    if (ports.has(port)) { console.error(`FAIL: port ${port} conflict between "${ports.get(port)}" and "${id}"`); errors++; }
    ports.set(port, id);
  }
  if (host && host !== '127.0.0.1' && host !== 'localhost') {
    console.error(`FAIL: bridge "${id}" uses non-localhost bind_host "${host}"`); errors++;
  }
  const serverDir = join(root, 'servers', id);
  if (!existsSync(join(serverDir, 'README.md')) || !existsSync(join(serverDir, 'mcp.example.json'))) {
    console.error(`FAIL: bridge "${id}" missing servers/${id}/README.md or mcp.example.json`); errors++;
  }
}

// 2. Validate catalog/top-20.yaml (must have exactly 20 unique curated tools)
const catPath = join(root, 'catalog', 'top-20.yaml');
if (!existsSync(catPath)) {
  console.error('FAIL: missing catalog/top-20.yaml'); errors++;
} else {
  const cat = readFileSync(catPath, 'utf8');
  const toolsPart = cat.split(/\r?\ntools:\r?\n/)[1] || '';
  const tBlocks = toolsPart.split(/\r?\n\s*-\s+id:\s*/).filter(Boolean).map((b, i) => i === 0 ? b.replace(/^\s*-\s+id:\s*/, '') : b);
  const tIds = new Set();
  for (const tb of tBlocks) {
    const tid = tb.split(/\r?\n/)[0].trim();
    if (!tid) continue;
    if (tIds.has(tid)) { console.error(`FAIL: duplicate catalog tool id "${tid}"`); errors++; }
    tIds.add(tid);
    if (!/category:/.test(tb) || !/profiles:/.test(tb) || !/mcp_transport:/.test(tb)) {
      console.error(`FAIL: catalog tool "${tid}" missing required field`); errors++;
    }
  }
  if (tIds.size !== 20) {
    console.error(`FAIL: catalog/top-20.yaml has ${tIds.size} tools (expected exactly 20)`); errors++;
  }
}

// 3. Validate templates/secrets.env.tpl (every non-comment line must use op:// reference)
const tplPath = join(root, 'templates', 'secrets.env.tpl');
if (existsSync(tplPath)) {
  const lines = readFileSync(tplPath, 'utf8').split(/\r?\n/);
  for (const [idx, line] of lines.entries()) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith('#')) continue;
    if (!/^[A-Z0-9_]+=op:\/\/[A-Za-z0-9_.-]+\/[A-Za-z0-9_.-]+\/[A-Za-z0-9_.-]+$/.test(trimmed)) {
      console.error(`FAIL: templates/secrets.env.tpl line ${idx + 1} is not a strict op:// reference: ${trimmed}`);
      errors++;
    }
  }
}

// 4. Secret scan across all key config files
const secretRe = /(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{30,}|ops_[A-Za-z0-9]{20,})/;
for (const rel of ['registry.yaml', 'catalog/top-20.yaml', 'templates/secrets.env.tpl']) {
  const p = join(root, rel);
  if (existsSync(p) && secretRe.test(readFileSync(p, 'utf8'))) {
    console.error(`FAIL: possible secret token detected in ${rel}`); errors++;
  }
}

if (errors > 0) process.exit(1);
console.log(`OK: ${ids.size} local bridges, 20 catalog tools, op:// template validated, unique ports, localhost-only, zero secrets.`);
