# Goal header

Every operator prompt starts with this header, followed by the operator's own instruction.

When a retained algorithm has feasible results:

```
The sole goal: create an algorithm stronger than the current best, %s, whose mean on feasible instances is %.1f.
```

When no retained algorithm has a usable solution on any instance:

```
The sole goal: create an algorithm that actually works; no incumbent has a usable solution on any instance.
```

Then the ranking of the retained algorithms:

```
Current results, strongest first (lower scores are better):
  <one line per retained algorithm>
```

Each line is `<name>: <mean score on feasible instances>`, followed by `(feasibility <p>%; remaining instances had no usable solution)` when some instances failed, or `<name>: no feasible solution on any instance (0% feasibility)`.
