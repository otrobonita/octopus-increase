# Top 20 Developer MCP & CLI Catalog

Source of truth: [top-20.yaml](./top-20.yaml).  
**Context-budget rule:** Keep only **3–5 MCP servers active** at a time per project profile so tool schemas don't bloat the model's context window.

| # | Tool | Category | CLI | MCP Transport & Endpoint / Command | Auth | 1Password Ref (`op://`) |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **GitHub** | core-dev | `gh` | `http` · `https://api.githubcopilot.com/mcp/` | OAuth / Token | `GITHUB_TOKEN` |
| 2 | **Vercel** | cloud-deploy | `vercel` | `http` · `https://mcp.vercel.com` | OAuth / Token | `VERCEL_TOKEN` |
| 3 | **Supabase** | data-backend | `supabase` | `http` · `https://mcp.supabase.com/mcp` | OAuth / Token | `SUPABASE_ACCESS_TOKEN` |
| 4 | **Firebase** | data-backend | `firebase` | `stdio` · `npx -y firebase-tools@latest mcp` | OAuth | *(browser login)* |
| 5 | **Cloudflare** | cloud-deploy | `wrangler` | `http` · `https://observability.mcp.cloudflare.com/sse` | OAuth / Token | `CLOUDFLARE_API_TOKEN` |
| 6 | **Stripe** | payments | `stripe` | `http` · `https://mcp.stripe.com` | Token / OAuth | `STRIPE_API_KEY` |
| 7 | **Netlify** | cloud-deploy | `netlify` | `stdio` · `npx -y @netlify/mcp` | OAuth / Token | `NETLIFY_AUTH_TOKEN` |
| 8 | **Fly.io** | cloud-deploy | `flyctl` | CLI-first | OAuth / Token | `FLY_API_TOKEN` |
| 9 | **Railway** | cloud-deploy | `railway` | `stdio` · `npx -y @railway/mcp-server` | OAuth / Token | `RAILWAY_TOKEN` |
| 10 | **Neon Postgres** | data-backend | `neonctl` | `http` · `https://mcp.neon.tech/mcp` | OAuth / Token | `NEON_API_KEY` |
| 11 | **AWS** | cloud-deploy | `aws` | `stdio` · `uvx awslabs.core-mcp-server@latest` | SSO / Keys | `AWS_ACCESS_KEY_ID` + `AWS_SECRET_ACCESS_KEY` |
| 12 | **Google Cloud** | cloud-deploy | `gcloud` | `stdio` · `npx -y @google-cloud/gcloud-mcp` | OAuth | *(browser login)* |
| 13 | **Docker Desktop** | infra | `docker` | `stdio` · `docker mcp gateway run` | OAuth / Token | `DOCKER_TOKEN` |
| 14 | **Playwright** | testing-docs | `playwright` | `stdio` · `npx -y @playwright/mcp@latest` | None | — |
| 15 | **Chrome DevTools** | testing-docs | — | `stdio` · `npx -y chrome-devtools-mcp@latest` | None | — |
| 16 | **Context7 Docs** | testing-docs | — | `stdio` · `npx -y @upstash/context7-mcp` | Optional Token | `CONTEXT7_API_KEY` |
| 17 | **Linear** | product-design | — | `http` · `https://mcp.linear.app/mcp` | OAuth / Token | `LINEAR_API_KEY` |
| 18 | **Notion** | product-design | — | `http` · `https://mcp.notion.com/mcp` | OAuth / Token | `NOTION_TOKEN` |
| 19 | **Figma** | product-design | — | `http` · `https://mcp.figma.com/mcp` | OAuth / Token | `FIGMA_ACCESS_TOKEN` |
| 20 | **Sentry** | observability | `sentry-cli` | `http` · `https://mcp.sentry.dev/mcp` | OAuth / Token | `SENTRY_AUTH_TOKEN` |

## Profiles (for `scripts/install-profile.ps1`)
- **`core-dev`:** `github`, `vercel`, `supabase`, `firebase`, `stripe`, `playwright`, `context7`
- **`cloud-deploy`:** `vercel`, `cloudflare`, `netlify`, `flyio`, `railway`, `aws`, `gcloud`, `sentry`
- **`data-backend`:** `supabase`, `firebase`, `neon`
- **`product-design`:** `linear`, `notion`, `figma`
- **`testing-docs`:** `playwright`, `chrome-devtools`, `context7`
- **`full`:** All 20 tools (plus `1password-cli` bootstrap)

## Connectors
Skills, MCP servers and connected apps to try next: [connectors.yaml](./connectors.yaml). Listed means wanted, not vetted.  
**On demand only:** enable a connector for the task that needs it, then disable or remove it. Nothing here is always on.
