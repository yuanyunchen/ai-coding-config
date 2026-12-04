---
name: readme-partner
description: Write or revise a concise README.md for an agent-operated workflow, grounded in the repository's code. Invoke by name for workflow documentation that shows data flow and how a user requests the workflow. It documents existing behavior only; changing the workflow's code needs a separate request.
disable-model-invocation: true
---

# Readme Partner

Produce one polished `README.md` with an embedded Mermaid flowchart. In under five minutes, a new reader should understand what the system does, how data moves through it, and how to ask the agent to run it. Favor brevity over completeness.

## Trace the Code

- Find the supported entry points and follow their calls through modules, configuration, and data transformations. Identify actual inputs, stage boundaries, outputs, branch conditions, and what happens on failure.
- Check how the agent receives requests, obtains inputs, and returns or writes results. Check config defaults and the code that implements the workflow. Use existing docs as pointers, not evidence. Do not invent capabilities, inputs, dependencies, or steps; leave unsupported claims out.

## Write the README

Lead with a one-sentence purpose, then use the following in priority order. Size the README to the workflow; omit any section that would be empty, trivial, or redundant.

Describe what the workflow does, when a rule applies, and what result the reader should expect. If concise plain sentences can explain a design choice, use those instead of quoting or pointing to a skill or code block. Omit internal commands and implementation details; include exact names or paths only when readers need them to provide inputs, configure the workflow, or find or verify results.

1. **Workflow:** Use a single Mermaid flowchart for the workflow overview. Add separate flowcharts for details only if explicitly requested. Show the main stages and how data moves from input to output. Name calculations that determine a result or drive a later decision, using a short action label. Show decisions only when the alternatives change the main path or produce meaningfully different results; label the condition or outcome briefly. Leave out routine checks, retries, and helper calls. Keep formulas, detailed conditions, and failure notes outside the diagram. Add a sequence diagram only when distinct agents, services, or APIs genuinely interact and message order adds information the flowchart does not convey.
2. **Stages:** One line per stage: input -> responsibility -> output. No paragraphs. Include transformations and handoffs that the flowchart does not already explain.
3. **I/O and tools:** Use a compact table for required inputs, result locations, and any tools or settings the reader needs to use.
4. **Run:** Tell users how to request the workflow through the supported agent interface. Give one short example prompt using descriptive placeholders for workflow and data names. Show how to supply any required inputs or constraints without naming a specific workflow, dataset, or file in the example. End the prompt with a `Goal:` line that states the expected result and how the agent should verify it before reporting success. Use checks the workflow supports, and ask the agent to report any unmet or unverified criteria. Mention follow-up choices or approvals only if the workflow requires them. Include a command or manual step only if the user must perform it; the agent runs the workflow.

Give each fact one home. Reuse stage names as signposts, but do not restate what the diagram, list, table, or prose already explains.

## Verify Before Delivery

- Render every Mermaid block with a renderer compatible with the target Markdown host. Confirm there is one overview flowchart and no unrequested detail flowcharts. Check that the overview is readable at a glance and shows the key calculations and decisions that determine the path or result. If a block fails to render, fix it and render it again. Treat the README as ready only after every block renders and passes review. If rendering is unavailable or still fails, hand off the README as a draft and name the outstanding check. A syntax check is not a substitute for rendering.
- Check that the example request uses a supported agent interface, uses placeholders for workflow and data names, and shows how to supply what the workflow requires. Confirm that its final goal gives the agent enough evidence to distinguish a completed job from an incomplete one. Verify documented behavior, settings, and result locations against the code or configuration that owns them. When safe and practical, fill in the placeholders with representative values and try the request through the agent. Distinguish what was exercised from what was checked by inspection.
