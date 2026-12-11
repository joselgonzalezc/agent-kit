# agent-kit

A portable way of working with AI coding agents: a constitution, generic agent roles, task
templates and documentation conventions. Independent of stack, project, spec tool and model vendor.
First consumer: `videogames-manager`.

## Principles

1. **One capable agent by default.** Delegate when it saves context, runs on a cheaper tier or gives
   an independent view. Roles are offered, not mandatory stages.
2. **Context is engineered, not dumped.** Agents read a one-line-per-rule digest and a pitfalls
   list, then open exactly the sections and line ranges they need. Handoffs pass file paths, not
   pasted content.
3. **The cheapest safe track wins.** A typo does not need a spec; a synced-schema change does.
4. **Evidence over assertion.** "Done" carries the commands that ran and their results.
5. **Vendor-neutral by construction.** Roles declare a tier (`deep | standard | fast`) and
   capabilities (`read | write | edit | exec | delegate`). An adapter maps them to a runtime.

## Layers of knowledge

| Layer         | Lifetime | Where                                             | Who writes         |
| ------------- | -------- | ------------------------------------------------- | ------------------ |
| Constitution  | years    | project constitution (Part A core + Part B rules) | owner (amendments) |
| Knowledge     | long     | `docs/`, decisions log, `.agents/context/`        | documenter         |
| Task context  | one task | `briefs/*.md` or `specs/<id>/`                    | architect / main   |
| Working state | one run  | the agent's own context                           | —                  |

## Layout

```
core/
  AGENTS.template.md          project entry point: commands, bindings, workflow, protocol
  constitution/
    core.md                   C1–C14 portable principles + governance
    constitution.template.md  Part A (core, verbatim) + Part B (project rules)
    profiles/
      frontend-web.md         FE.* — TypeScript web app / component library
      backend-service.md      BE.* — API / service / worker
      offline-sync.md         OS.* — local-first clients with background sync
  roles/                      architect, reviewer, developer, documenter, commiter
  spec-track.md               how the main session runs a feature
  templates/                  brief, adr, pitfalls, rules-digest
  tools/scout.sh              read-only delegate to a cheaper second model (Antigravity CLI)
  tools/testgen.sh            unit-test drafts by a second model in a throwaway worktree
  docs-structure.md           numbered developer docs + Diátaxis user guide
adapters/
  claude/                     renderer → .claude/agents/*.md, tier/capability map, CLAUDE.md
  generic/                    how to use the kit with any other runtime
install.sh
```

## Roles

| Role       | Tier     | Worth delegating when                                      | Never                         |
| ---------- | -------- | ---------------------------------------------------------- | ----------------------------- |
| architect  | deep     | research is heavy or the design is not obvious             | writes code                   |
| developer  | standard | implementation would bloat the main context                | redesigns contracts           |
| reviewer   | standard | contracts, data, security or concurrency need fresh eyes   | edits anything but its review |
| documenter | standard | several docs, drift audit, new pages                       | edits code or specs           |
| commiter   | fast     | committing (cheap, and keeps git noise out of the session) | rewrites history              |

There is no orchestrator role: the main session runs the spec track (`core/spec-track.md`).

## Tracks

| Track   | When                                                         | Flow                                                  |
| ------- | ------------------------------------------------------------ | ----------------------------------------------------- |
| direct  | small, obvious, no contract change; clear bug                | do it → commiter                                      |
| brief   | fix / refactor / small feature without new public contract   | design → review if risky → implement → commiter       |
| spec    | feature, new entity, persisted/synced/public contract change | design → review → owner → tasks → implement per phase |
| consult | design question                                              | answer, or architect                                  |

The spec track works with any spec tool (spec-kit or none); the brief track needs none.

## Token budget rules

- Long contexts are the main cost: new session or agent per task and per spec phase.
- Each agent starts cold: delegate only what repays its start-up reading.
- Grant a role only the tools it uses; every tool schema is paid on every call.
- `AGENTS.md` is loaded on every turn of every agent: keep it short and link out.
- Agents read the digest and the pitfalls that match their area, not whole files by ritual.
- Agents return short replies pointing at files.
- Tier and reasoning effort are set per role in the adapter; use `deep` only where decisions are made.

To measure the effect of a change, compare periods:
`python3 -I tools/usage-report.py <project> --since YYYY-MM-DD --until YYYY-MM-DD`.

## Adopt in a project

```bash
~/Documents/personal/agent-kit/install.sh <project> --adapter claude \
  --constitution docs/constitution.md        # or .specify/memory/constitution.md with spec-kit
```

Then:

1. Fill `AGENTS.md`: project summary, commands, layout, **Agent bindings**, doc-impact map.
2. Write Part B of the constitution from the profiles that apply; bind real paths and names.
3. Write `.agents/context/rules-digest.md` (one line per rule, same ids).
4. Start `.agents/context/pitfalls.md` empty; add traps as they bite.
5. `CLAUDE.md` just imports `AGENTS.md`; keep Claude-only mechanics there.

## MCP tools, skills and plugins

The kit ships **no** MCP servers, provider skills or credentials: integrations are per account or
per project, never core (C2/C3).

- **Account level.** Connectors, skills and plugins added on claude.ai sync into Claude Code and
  are available in every project. Do not re-create them as kit skills (name clashes, duplicate
  tools, wasted context).
- **Project level.** Stack-specific servers (a database host, a deploy platform) go in the
  project's `.mcp.json`, with secrets only in the shell env (`${VAR}`), never in a file.
- **Roles.** A rendered subagent sees only the tools in its frontmatter, so MCP tools must be
  granted. In the project's `.agents/adapters/claude.json`, define tool groups under
  `capabilities` (e.g. `"infra-read": ["mcp__<server>__list_x", …]`) and grant them per role in
  `extraTools` (`"developer": ["browser"]`), only where they get used. Keep `commiter` without MCP tools.
- **Safety.** List destructive MCP tools (delete, restore, rotate, raw SQL on production) under
  `permissions.deny` in the project's `.claude/settings.json`; allow only read tools.

## Update a project

```bash
~/Documents/personal/agent-kit/install.sh <project> --adapter claude --update
```

Refreshes roles, templates and the renderer (kit-owned), keeps `AGENTS.md`, the constitution,
context files and `claude.json` (project-owned), then re-renders `.claude/agents/`.
Improve a role here, in the kit, and push it to every project with `--update` — do not fork roles
per project; put project specifics in `AGENTS.md` bindings.
