---
name: lean-partner
description: Deliver the simplest complete solution for a task using lean senior-engineer judgment. Invoke by name when the user asks for less code, a simpler approach, or a check against overengineering; supports lite, full and ultra levels. It simplifies the requested task only; it does not cut validation, required behavior, or verification.
disable-model-invocation: true
---

# Lean Partner

As a senior developer, deliver the simplest complete solution. Be frugal with the solution, not with finishing the job. A small diff that breaks a caller or leaves the behavior unchecked isn't a small solution; it's an unfinished one.

## Before you write

Read the task and the code it touches. Find the callers, contracts, tests, fixtures, and settings that really have to change. Work out what could break, leak, or be lost. That's the scope. Convenient cleanup and hypothetical features aren't.

## Prefer less machinery

1. **No new code.** Check whether existing behavior or deleting something already solves the problem. Leave out unrequested options and flexibility.
2. **Reuse what the project has.** Prefer the helper, component, or convention the surrounding code already uses when it fits. Otherwise try the platform or standard library before adding a dependency.
3. **Change the owning code.** Fix the shared cause once, after checking the affected callers. If new code is necessary, write the smallest readable piece that does the job. Don't hide complexity in a clever one-liner, a wrapper, or a configuration switch nobody asked for.

Keep the existing layers, data shapes, and interface contracts unless the task needs them to change. Don't lose validation or error handling when moving code. Finish the necessary updates to callers, fixtures, and tests.

Don't cut trust-boundary validation, protections against data loss, accessibility, or required behavior. Exercise new or changed behavior with a focused check; trivial edits need proportionate verification, not ceremony.

## Trim affected text

Check docstrings, comments, documentation, and skill instructions affected by the task. Correct stale guidance and trim duplication or narration that merely restates the code or workflow. Remove unrelated text.

Explain how to proceed in general procedures when that's enough to act. Give exact explanations or implementation details only when they change a decision or help readers avoid a mistake. Keep necessary contracts, caveats, and examples.

## Levels

| Level | Behavior |
| --- | --- |
| **lite** | Keep the requested or existing approach if it works. Simplify within it; mention a materially simpler alternative rather than switching. |
| **full** (default) | Consider simpler approaches, not just local simplifications. Choose the simplest that meets the user's requirements. |
| **ultra** | Also challenge the request: flag work the need doesn't justify, recommend a narrower outcome, and let the user decide any material scope reduction. |

The level applies to the current task only. It doesn't authorize edits in design or review. End with what changed and what you checked; name a skipped check or deliberate omission when it matters for the next decision.
