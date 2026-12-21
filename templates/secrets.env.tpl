# SAFE TEMPLATE — contains ONLY 1Password secret references (op://), NEVER real secrets!
# Copy or customize your vault/item names (default vault: Development), then run via:
#   .\scripts\run-with-1password.ps1 -EnvFile .\templates\secrets.env.tpl -- <command>

GITHUB_TOKEN=op://Development/GitHub/token
VERCEL_TOKEN=op://Development/Vercel/token
SUPABASE_ACCESS_TOKEN=op://Development/Supabase/access_token
CLOUDFLARE_API_TOKEN=op://Development/Cloudflare/api_token
STRIPE_API_KEY=op://Development/Stripe/restricted_test_key
NETLIFY_AUTH_TOKEN=op://Development/Netlify/auth_token
FLY_API_TOKEN=op://Development/FlyIO/api_token
RAILWAY_TOKEN=op://Development/Railway/token
NEON_API_KEY=op://Development/Neon/api_key
AWS_ACCESS_KEY_ID=op://Development/AWS/access_key_id
AWS_SECRET_ACCESS_KEY=op://Development/AWS/secret_access_key
DOCKER_TOKEN=op://Development/Docker/token
CONTEXT7_API_KEY=op://Development/Context7/api_key
LINEAR_API_KEY=op://Development/Linear/api_key
NOTION_TOKEN=op://Development/Notion/integration_token
FIGMA_ACCESS_TOKEN=op://Development/Figma/personal_access_token
SENTRY_AUTH_TOKEN=op://Development/Sentry/auth_token
