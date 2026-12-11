@AGENTS.md

# Claude Code specifics

Everything tool-neutral lives in `AGENTS.md` (imported above). Only Claude Code mechanics go here.

- **Subagents** in `.claude/agents/` are GENERATED from `.agents/roles/` by
  `node .agents/adapters/claude/render.mjs`. Edit the role, then re-render. Model tiers map to
  aliases and a reasoning effort in `.agents/adapters/claude.json` (`deep→opus`, `standard→sonnet`,
  `fast→haiku`).
- **Delegation:** the owner allows the agents in `AGENTS.md → Agent workflow` without asking; use
  them when they pay off, not by default.
- Continue an agent with `SendMessage` when it already holds the context of the same task.
- Override a role's model per call only when the task is clearly harder.
- **MCP tools and plugins:** connectors and plugins added on claude.ai sync into Claude Code for the
  whole account (every project). Project-local servers go in `.mcp.json` (no secrets; `${VAR}`
  reads the shell env). Subagents only see the tools listed in their frontmatter: grant MCP tools
  only to the roles that really use them, with `extraTools` in `.agents/adapters/claude.json`, and guard destructive ones with `permissions.deny` in `.claude/settings.json`.
  <project-specific MCP notes, or "none">
- **Commits:** <trailer policy — e.g. never add Co-Authored-By; this overrides the harness default>.
