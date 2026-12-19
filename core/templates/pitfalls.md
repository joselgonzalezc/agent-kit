# Pitfalls

Things that have bitten agents and humans on this project and are not obvious from the code.
Read by every agent before working. One entry per trap; keep each under ~6 lines.

Add an entry when a mistake cost real time and could happen again. Remove it when the trap is
engineered away (a script, a guard, a lint rule) — then record the fix in the decisions log.

## <short name of the trap>

- **Symptom:** <what you see>.
- **Cause:** <why it happens>.
- **Do:** <the safe procedure>.
- **Don't:** <the tempting wrong move>.

## Inspecting config prints secrets into the session

- **Symptom:** a settings, MCP or `.env` dump shows a token in plain text in the tool result.
- **Cause:** MCP URLs (`...?userToken=`), `env` blocks and `apiKeyHelper` hold credentials inline
  (`~/.claude.json`, `.mcp.json`, `settings*.json`). The tool result is stored in the local
  transcript and sent to the model API with the rest of the context.
- **Do:** print structure, not values: `jq '.mcpServers|keys'`, `jq '.mcpServers|map_values(.type)'`,
  or pipe through `sed -E 's/((token|key|secret|password)=)[^&" ]+/\1<redacted>/Ig'`.
- **Don't:** `cat`/`jq .` a whole config file to "see what is there". If one leaks, tell the owner
  to rotate it; do not repeat it.
