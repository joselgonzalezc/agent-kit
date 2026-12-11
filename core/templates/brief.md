# Brief: <title>

| id                  | track              | size        | status                             |
| ------------------- | ------------------ | ----------- | ---------------------------------- |
| <YYYY-MM-DD>-<slug> | brief \| spec:<id> | S \| M \| L | draft → reviewed → approved → done |

## Goal

<The outcome from the user's point of view, and why it matters.>

## Current behaviour / root cause

<What happens now. For a bug: root cause with `path:line`, the reproduce command and its output.>

## Decision

<Chosen approach.>

Rejected:

- <alternative> — <why not, one line>

## Changes

- `path/to/file.ext` — <what it must do after the change>.

Contracts (public, persisted or synced shapes only):

```ts
// full signatures / types / schema
```

## Done when

- <observable criterion> — proven by <test or command>.

## Design proposal

<Only when the project requires one for visual changes: boards and status. Otherwise `none`.>

## Applicable rules

- `<rule id>` — <the rule in one line>.

## Edge cases

- <input/state> → <expected result>.

## Doc impact

- `<doc path>` — <what changes>. (or: `none` — <why>)

## Verification

```bash
<test command>
<lint command>
```

<UI: route(s), viewports, reference to compare against.>

## Review focus

<only what applies, or `no review needed`>

## Out of scope

- <thing that looks related but is not part of this change>

## Open questions

1. <question> — recommended: <answer>.

<!-- A review goes to <this-file>.review.md. The developer appends "## Implementation notes" below. -->
