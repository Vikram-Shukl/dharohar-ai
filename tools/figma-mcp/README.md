# Framelink Figma MCP (installed)
Repo: GLips/Figma-Context-MCP, npm figma-developer-mcp v0.13.2, MIT. Installed locally 2026-12-12.
Run (needs Figma personal access token):
  FIGMA_API_KEY=<token> ./node_modules/.bin/figma-developer-mcp --stdio
Token: figma.com -> profile -> Settings -> Security -> Personal access tokens -> Generate.
Scopes needed: file_content:read (minimum), file_metadata:read, file_dev_resources:read.
Then it can read Kole Jain "Software Sections" file P8WfgnVAH4Tw2r3VFgMlj7 layout data directly.
Never commit the token. Token goes in env only.
