# Spec track

For features, epics, new entities and persisted/synced/public contract changes. The main session runs
it: it already holds the owner's intent, so no orchestrator agent sits in between.

1. **Intake.** If scope, acceptance criteria or constraints are unclear, ask the owner before
   designing.
2. **Design** into `<spec-dir>/<id>/architecture.md` (brief template). Use the `architect` when the
   research would flood your context.
3. **Review.** Have the `reviewer` (`design` mode) attack that file; a contract change deserves a
   second pair of eyes. `Design-changing: yes` → continue the same architect with the findings. Still
   blocked after two rounds → take the conflict to the owner.
4. **Owner approval.** Scope, key decisions, risks accepted, open questions with a recommended answer.
5. **Artefacts**, with the spec tool from the bindings (spec → plan → tasks):
   - tasks grouped in phases that each end verifiable, so one developer run covers one phase;
   - each task names the files, the outcome, the contract signatures it must meet, its tests, rule
     ids and verify command;
   - owner actions are tagged `[owner]` and written for how the target really deploys;
   - large documentation work is tagged `[docs]`.
6. **Implement** phase by phase, a fresh developer run per phase.
