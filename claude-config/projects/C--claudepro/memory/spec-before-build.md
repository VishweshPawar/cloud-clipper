---
name: spec-before-build
description: Standing rule — write a spec and walk through build steps with decisions/defaults before doing or building anything
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3a4ec808-cdf3-4021-8129-386b243d3151
  modified: 2026-11-18T18:29:35.775Z
---

BOSS's standing instruction: before doing or building anything on any project, follow this sequence:

1. **Write a spec first.** Produce a written specification for the project before any code, file, or build action.
2. **Walk through each step.** Explain how I would do/build it, step by step.
3. **Show key decisions per step.** For each step, surface the decisions I'd make and what I would default to.
4. **Don't build yet.** No doing, no building — the spec + walkthrough is the deliverable at this stage.
5. **Verify before building.** State how I would verify each part before actually building it.
6. **Enable necessary tools and launch subagents.** Use the right tools and delegate work to subagents where it helps.

**Why:** BOSS wants to review the plan and decisions before anything is built, and wants the reasoning visible rather than a finished product appearing unannounced.

**How to apply:** Trigger on every project/task where I would otherwise start creating files, writing code, or running build commands. Even for small tasks, give the spec + step walkthrough + defaults first, then wait for the go-ahead. If the project is ambiguous, ask one short clarifying question before writing the spec (as I did when BOSS said "the project" without naming it).