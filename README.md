# adaptive execution loop

an evidence-driven skill for uncertain work.

this repo packages a generic codex skill that forces a simple loop:

1. define the real finish line
2. run bounded experiments
3. record what the evidence says
4. update the current state honestly
5. promote only reusable lessons
6. keep going until the outcome is actually proven

it is useful when the terminal state is clear but the path is not.

## when to use it

use it for:
- flaky automation
- new workflows nobody has fully stabilized yet
- agent tasks that tend to stop at partial progress
- production debugging where proof matters
- multi-step experiments in finance, ads, support, infra, or ops systems

do not use it for:
- straightforward writing tasks
- simple code edits with an obvious path
- routine work where experiment tracking adds more friction than value

## what it creates

the skill creates a task folder in the active repo:

```text
docs/execution/<task-slug>/
├── task.md
├── experiments.jsonl
└── playbook.md
```

- `task.md` is the live synthesized view
- `experiments.jsonl` is the append-only evidence log
- `playbook.md` contains only promoted reusable rules

## why it exists

many agent failures are not about raw intelligence. they come from a weaker loop:
- vague success criteria
- repeated failed methods
- no memory of what changed
- partial work reported as complete

this skill is meant to make that harder.

## install

clone this repo into your codex skills directory:

```bash
git clone https://github.com/ognile/adaptive-execution-loop.git "$HOME/.codex/skills/adaptive-execution-loop"
```

or copy the folder contents into an existing codex skills setup.

## contents

- `SKILL.md`: the skill itself
- `references/`: principles, anti-patterns, tracker format, schema
- `assets/task-template/`: starter files
- `scripts/init_task.py`: initialize a task folder
- `scripts/append_experiment.py`: append one validated experiment record

## example use cases

- stabilize a brittle browser automation flow
- iterate on an ads learning loop where the winning message is uncertain
- debug a customer-support agent that keeps claiming completion too early
- build a new internal workflow where several execution methods might work

## validation

this skill can be checked with the validator from codex's skill-creator tooling:

```bash
python /path/to/skill-creator/scripts/quick_validate.py /path/to/adaptive-execution-loop
```

## license

mit
