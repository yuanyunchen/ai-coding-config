---
name: grilling
description: "Internal subskill of grill-me: relentless one-question-at-a-time interview on a plan or design. Loaded via grill-me only (deregistered from global)."
---

Interview me relentlessly about the decisions that materially affect this plan until we reach a shared understanding. Walk down each relevant branch of the design tree, resolving dependencies between decisions one by one. Ask first about the unresolved decision that would change the plan most. For each question, explain why it matters and give your recommended answer and its tradeoff.

Ask the questions one at a time, waiting for feedback on each question before continuing. Asking multiple questions at once is bewildering.

If a question can be answered by exploring the codebase, explore the codebase instead.

Use each answer to narrow the next question. If an answer conflicts with an earlier decision, surface the conflict rather than carrying both forward. Stop when the material decisions are settled, no further question or evidence check would help, or the user asks to stop. Summarize the decisions and remaining risks or evidence gaps.

Do not start implementation. Keep the interview in the conversation unless `--docs` was requested; in that case, follow the domain-modeling subskill for glossary and ADR updates.
