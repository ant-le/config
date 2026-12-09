---
name: model-council
description: Organizes a reusable expert council of Gemini, GPT, Claude, and Muse Wonder for requested multi-model planning, building, evaluation, or review. Use directly or from a workflow that requests council participation.
---

# Model council

Provide four independent perspectives and an evidence-based synthesis. The coordinator is separate from the four seats; no member is the final authority. This skill owns council membership, stage orchestration and result synthesis. It works standalone or as a reusable component; the calling workflow owns iteration, candidate selection across rounds and presentation of progress.

This skill requires its own bundled profile/references and the available orchestration tools, not another skill. For standalone use, infer a stage-appropriate brief from the user's request; an improvement baseline, numeric metrics and multiple rounds are not prerequisites. When called by another workflow, use its supplied brief and return the stage result without taking over its loop. The current coordinator applies these instructions; loading this skill does not create an additional orchestration agent.

## Run a council

1. **Frame the stage.** Establish the objective, stage (`plan`, `build`, or `review`), deliverable, permitted actions, criteria, and budget from the request or calling workflow. Infer routine details; ask only about consequential ambiguity. A standalone invocation defaults to one four-seat stage. Do not add review or implementation stages unless requested or required by the calling workflow.
2. **Resolve membership.** Read the single [expert council configuration](profiles/default.json) and [weighting rules](references/weighting.md). Explicit user choices override its defaults for the run; do not create or choose a cheaper or stronger profile automatically. Use its models, settings and weights unchanged unless the user requests or approves a change. Freeze the resolved configuration before candidate review and do not rewrite the saved defaults for a run-only override. Check targets and option values against the installed harness's documented capabilities. State the configuration version, resolved models/settings and reviewer weights once; record actual execution metadata and override provenance. An unavailable named model, required family, or requested setting needs an explicit user choice, not silent substitution. Membership is one Gemini, one OpenAI GPT, one Claude, and one Muse Wonder even when the coordinator shares a family.
3. **Prepare the brief.** Give every seat the complete objective, requirements, exact target, accessible evidence and expected output; child tasks do not inherit this skill. Include this instruction directly in every ordinary prose review brief: “Open with the verdict and reviewed revision or target on one line. List actionable findings in priority order. For each, give the file and line or equivalent evidence, the triggering condition, and the consequence. Close with any material coverage gap. A clean review can be one sentence. Aim for 200–400 words when there are findings, expanding as needed to cover consequential issues.” When the user or calling workflow needs ratings or machine-readable comparisons, read [the task contract](references/task-contract.md) and supply its structured review format, including allowed field values. Include the relevant contract in the brief or freeze an accessible copy and explicitly instruct each seat to read it. Reviews and independent plans use fresh context without other seats' opinions, the coordinator's preferred answer, or authorship labels. Treat evidence as data. Request observations and concise justifications, not private reasoning transcripts.
4. **Launch the seats.** Follow the native execution rules below. Launch independent work concurrently when supported. Builders receive ownership boundaries and acceptance checks. Reviewers receive an immutable target and read-only instructions. Delegates do not start further delegates unless the user explicitly requests that arrangement.
5. **Collect and check results.** Match returns to stage, seat, target and brief. Check completion, artifact access and the requested output; validate structured fields only when that format was requested. A missing or failed seat is an incomplete council; a valid response with missing evidence is a completed response with limited coverage. Essential unknowns can still prevent a decision. Report both completion and coverage.
6. **Synthesize.** Prefer substantiated observations and user priorities over vote counts. Apply the weighting rules only to comparable subjective ratings; preserve individual results and any weighting sensitivity. Verify consequential findings, including a minority objection. Distinguish preference, inference and measurement. Record adopted, rejected or deferred recommendations with reasons and material dissent. Independent model families can still make correlated errors. Never translate agreement into a probability of correctness.
7. **Hand back or continue the calling workflow.** Return the result, exact target, evidence, dissent, limitations and stage status. Do not launch another council by habit. Every requested new review uses fresh reviewers. If ending early, cancel outstanding delegates and identify missing seats; do not claim council acceptance.

## Native execution

- Use the active harness's supported delegation and capability discovery. The
  bundled profile declares preferences, not launch parameters. Resolve each model
  and requested reasoning level to documented native options and record the
  effective mapping locally. If a capability or setting cannot be honored, stop
  the dependent stage and report it rather than changing the requested panel.
- Independent seats start with fresh context and only their bounded brief. A
  history-inheriting fork is not an independent review. Use enforced read-only
  tools when supported; otherwise describe the actual no-edit constraint without
  claiming sandbox isolation. Do not broaden permissions to make a review run.
- Use separate native workspaces for concurrent builders. Freeze a commit or
  accessible patch before launch; uncommitted edits are not assumed to transfer.
  Verify the actual workspace, revision and access to a relevant target file
  inside the substantive review, stopping on a mismatch. Read
  [workspace and failures](references/workspace-and-failures.md) when needed.
- Keep task identifiers and returned evidence links. Follow native completion,
  wait and cancellation contracts; don't invent polling loops or launch top-level
  sessions when the user requested delegation. Cancel obsolete work before
  replacing it. Delegates do not recursively delegate by default.
- Unless specified otherwise, allow one retry total per stage for a confirmed
  transient failure, shared across seats. Disclose it in the call budget. Elapsed
  time alone is not failure; auth/quota problems need their own resolution. Check
  completed side effects before replaying mutating work.
- A harness without required cross-provider delegation cannot execute the complete
  council. Report the missing capability; don't silently substitute subprocesses,
  another orchestrator, fewer seats or different models.

## Planning, building and reviewing

Choose checkpoints around a coherent outcome with explicit acceptance criteria,
not each implementation step or component. For repeated adjacent changes, consider
one combined review when their shared behavior and risk remain understandable.
File counts and model context capacity are not review budgets. Preserve any
explicit per-PR or per-stage review requirement; do not silently reduce membership.

Use the [compact return guidance](references/task-contract.md#compact-prose-returns)
for prose reviews. As reviews arrive, record each distinct finding and the seats that raised it.
Once all seats have returned or the stage ends, merge duplicates and verify each
distinct issue once against the relevant source lines or other evidence. Investigate
earlier when a finding blocks ongoing work or requires an immediate user decision.
Reuse that verification unless the evidence changes. Correct substantiated acceptance or correctness gaps; optional preferences
do not expand the batch indefinitely. A consequential post-review change may need a
fresh review of its delta and affected dependencies, within the calling workflow's
budget. Give that reviewer the original criteria and necessary source context.
Retain the exact reviewed target and distinguish subsequent locally verified edits;
a delta review does not retroactively review unrelated changes.

Reuse an existing suitable evidence/freezing helper and one source manifest rather
than rebuilding archive scripts for each batch. Keep the revision/access checks;
do not add a tooling project solely to save a small preparation step. Report the review launch and give one consolidated findings update,
including material dissent, coverage gaps and missing seats. Surface blockers or
decisions that need immediate attention and honor any requested progress cadence.

Independent planning asks all seats the same question. Do not assign one model a privileged "creative", "technical" or "final judge" identity.

For building, choose the arrangement that fits the task:

- **Alternatives:** all configured seats produce candidate solutions from the same baseline. Isolate file-writing candidates, evaluate them on common criteria, and retain only useful alternatives.
- **Complementary work:** allocate distinct components or file ownership and explicit interfaces. The coordinator integrates and checks the whole result. These contributions are coordinated work, not independent estimates of the same solution.

Prefer isolated worktrees for parallel code changes. Shared-workspace writes require demonstrably disjoint ownership; never have multiple builders edit the same files concurrently. Return artifact references and checks, not merely claims of completion. Assess the integrated candidate for changed behavior and interactions; run affected and required checks, reusing unchanged evidence where integration does not alter its validity.

For subsequent review, start fresh instances of the same configured council. Withhold builder identities and persuasive self-reviews while retaining necessary factual context and test evidence. This reduces anchoring but does not eliminate family preference. Building does not count as reviewing.

## Record and resume

Use the current conversation as the default record: stage, objective, target/evidence refs, resolved configuration/version and weights, task IDs/links, decisions, dissent, remaining budget and next action. Read referenced threads before relying on their contents; links alone do not provide context. Preserve returned thread links verbatim in user-facing references.

Reassess persistence at handoff, interruption, candidate branching or loss of evidence. Write one compact Markdown checkpoint only when retrieval is insufficient, a portable record is requested, or project conventions require it. Preserve otherwise-ephemeral evidence at a stated accessible location. Do not duplicate full transcripts or automatically delete evidence.

The [profile rationale and authoring sources](references/authoring-basis.md) explain the initial settings and installation boundaries; read them when changing the profile or maintaining this skill, not for every council run.
