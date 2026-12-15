# O3: Fusion

## Instruction

Fuse REF_a and REF_b at the mechanism level; do not merely build a switch that chooses between them.

## Materials in the working directory

`REF_a.py` and `REF_b.py` (the most complementary retained pair) and `SCORES.md`, which lists the instances each one wins and their result matrix (template below).

## SCORES.md template

```
REF_a (%s) is best on: %s
REF_b (%s) is best on: %s

%s
```

The four `%s` slots are the name of REF_a, the instances it wins, the name of REF_b and the instances it wins; the last `%s` is their per-instance result matrix.
