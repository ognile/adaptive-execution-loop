# tracker format

## source of truth

- `experiments.jsonl` is the source of truth.
- `task.md` is the current synthesized view.
- `playbook.md` contains promoted reusable rules only.

## task.md

keep these sections in this order:

1. title
2. north star
3. exact success criteria
4. constraints
5. current state
6. active todo
7. current understanding
8. proven wins
9. open risks

rules:
- update it throughout the task, not just at the end
- keep it concise and decision-relevant
- summarize from experiments instead of duplicating them

## experiments.jsonl

append-only. one json object per line.

required keys:
- `experiment_id`
- `timestamp`
- `task_slug`
- `hypothesis`
- `action`
- `expected_signal`
- `result`
- `decision`
- `status`
- `evidence`
- `promote_to_playbook`

optional key:
- `playbook_note`

status must be one of:
- `confirmed`
- `rejected`
- `inconclusive`

evidence should reference concrete proof:
- artifact ids
- file paths
- attempt ids
- endpoints
- screenshots
- log files

## playbook.md

keep these sections in this order:

1. default execution loop
2. stable tactics
3. failure patterns
4. verification patterns
5. promotion rules

rules:
- write reusable rules only
- remove task-specific clutter
- prefer short imperative rules
