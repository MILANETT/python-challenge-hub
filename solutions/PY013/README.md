# PY013 — Reference Solution

This folder contains one complete implementation of the PY013 Community Performance Report.

## Run it

From the repository root, run:

    python solutions/PY013/solution.py

## Design notes

- **Question 1:** `sorted()` returns a new list. A named function is supplied through `key` to tell Python which dictionary value to compare. `reverse=True` changes the order to descending.
- **Question 2:** Generator expressions provide the Boolean values checked by `any()` and `all()`. `any()` needs at least one true result; `all()` needs every result to be true.
- **Question 3:** `min()` and `max()` use the same named key functions to compare members by challenge count and study time.
- **Question 4:** `sum()` adds the values produced by generator expressions. The average is the total study time divided by the number of members.
- **Question 5:** The report reuses the calculated results rather than repeating the same operations.

## Important learning points

- `sorted()` does not change the original collection; it returns a new sorted list.
- The `key` argument supplies the value used for comparison. It does not need to be a lambda; a named function works too.
- `any()` and `all()` return Boolean values.
- `min()` and `max()` can select complete records when `key` tells them which field to compare.
- `sum()` can consume a generator expression directly, so an intermediate list is not required.

This is one valid implementation. Alternative solutions are welcome when they meet the challenge requirements and remain readable.
