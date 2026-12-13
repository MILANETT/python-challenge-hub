# PY014 Reference Solution

This folder contains the reference implementation for **The Community Activity Feed**.

## Run

From the repository root:

```bash
python solutions/PY014/solution.py
```

## Concepts demonstrated

- `reversed()` to display member names in reverse order without changing the original list.
- `iter()` and `next()` to retrieve records one at a time.
- A default value with `next()` to handle an exhausted iterator without exception handling.
- A generator expression to create the selected activity stream.
- `map()` to extract and transform member data.
- `filter()` and `sorted()` to select and rank qualifying members.
- `zip()` and `enumerate()` to pair member names with challenge counts and number the results.
- Dictionary and set comprehensions to construct the requested collections.
- `sum()` and `all()` to calculate and evaluate community-wide conditions.

The solution is one possible implementation. Participants may use a different structure, provided their work satisfies the challenge requirements and appropriately demonstrates the required concepts.
