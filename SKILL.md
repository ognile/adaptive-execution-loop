---
name: adaptive-execution-loop
description: Formalize uncertain, frontier, or experiment-heavy execution work with a durable evidence loop. Use when the terminal state is clear but the path is uncertain, when multiple execution methods may need to be tested, when strong proof matters, or when Codex should create and maintain a task tracker under docs/execution with task.md, experiments.jsonl, and playbook.md.
---

# Adaptive Execution Loop

Create a task folder at the start of uncertain work. Use this skill to keep the work evidence-backed, transferable, and resumable by another agent without re-deriving context.

## Default Loop

1. Create `docs/execution/<task-slug>/` in the active repo with:
   - `task.md`
   - `experiments.jsonl`
   - `playbook.md`
2. Write the terminal success criteria in `task.md` before starting experiments.
3. Log every meaningful experiment in `experiments.jsonl`.
4. Keep `task.md` as the current synthesized view:
   - current state
   - active todo
   - current understanding
   - proven wins
   - open risks
5. Promote only reusable, evidence-backed lessons into `playbook.md`.
6. Continue until the terminal state is proven or a true external impossibility is evidenced.

## Execution Rules

- Treat `experiments.jsonl` as the source of truth.
- Treat `task.md` as the live synthesis, not the raw log.
- Treat `playbook.md` as promoted durable rules only.
- Log changed hypotheses, not repeated identical retries.
- Record evidence, not vibes.
- Distinguish:
  - task failure
  - wrong method
  - wrong verifier
  - partial success needing a better proof path
- Prefer small, falsifiable experiments over broad speculative changes.

## Tracker Discipline

- Initialize a task folder with `scripts/init_task.py`.
- Append experiments with `scripts/append_experiment.py`.
- Read [references/tracker-format.md](references/tracker-format.md) before changing tracker structure.
- Read [references/principles.md](references/principles.md) when deciding how to adapt the loop.
- Read [references/anti-patterns.md](references/anti-patterns.md) when the work starts looping without convergence.
- Use [references/experiment-schema.json](references/experiment-schema.json) as the canonical experiment shape.

## Promotion Rules

Promote a lesson into `playbook.md` only when:
- the result is supported by real evidence
- the lesson is reusable beyond one exact attempt
- the lesson changes what the default method should be next time

Do not promote:
- one-off hacks
- unresolved hunches
- lessons with weak or ambiguous proof

## Anti-Patterns

- Do not create a separate theory file; keep current understanding in `task.md`.
- Do not use the experiment log as a diary.
- Do not call something done without proof artifacts.
- Do not keep retrying the same failed method without a changed hypothesis.
- Do not let `playbook.md` become a dump of raw attempt history.

## Scripts

- `scripts/init_task.py`
  Create the task folder and seed the three durable artifacts.
- `scripts/append_experiment.py`
  Append one validated experiment record to `experiments.jsonl`.

## Templates

Use the starter files in `assets/task-template/` as the default structure for new tasks. Keep the headings stable so humans and llms can both navigate them quickly.
