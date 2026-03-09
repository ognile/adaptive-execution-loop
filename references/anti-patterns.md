# anti-patterns

## path locking

repeating the same failed route because it is already coded.

bad:
- “run it again and hope”

good:
- change the hypothesis, method, or verifier before retrying

## diary logging

long narrative notes that do not change decisions.

bad:
- “i felt like it was kind of close”

good:
- “click landed at x=330 y=879, button was partially offscreen, no submit mutation fired”

## redundant tracking

separate files for the same concept drifting apart.

bad:
- experiment log plus independent theory file with overlapping claims

good:
- experiment log as truth, `task.md` as synthesis

## weak proof

declaring success from a hopeful signal.

bad:
- one click event with no state change proof

good:
- artifact-backed success or failure with clear evidence

## premature reusable rules

turning one lucky tactic into a default method.

bad:
- “always use geometry clicks” after one success

good:
- “use geometry only after deterministic container resolution” after repeated evidence
