# PYTHON CHALLENGE #014

**Challenge ID:** PY014  
**Phase 5:** Pythonic Data Processing  
**Difficulty:** Intermediate  
**Challenge Type:** Phase 5 Consolidation  
**Deadline:** Sunday, 6 December 2026, at 8:00 PM EAT

**Topics Covered:**
- `reversed()`
- `iter()`
- `next()`
- Iterator exhaustion
- Applying Phase 5 collection-processing techniques together

## The Community Activity Feed

The Learning Analytics Team has finished building its weekly member reports. The team now wants to create a simple activity feed that can display member records in different orders and process them one at a time.

The membership data is growing, so the team wants to understand how iterators work and how they can be combined with the collection-processing techniques introduced throughout Phase 5.

Use the following records throughout the challenge:

```python
members = [
    {"name": "Amina", "challenges_completed": 8, "minutes_studied": 240, "topics": ["Python", "SQL"]},
    {"name": "Brian", "challenges_completed": 5, "minutes_studied": 180, "topics": ["Python", "Statistics"]},
    {"name": "Carol", "challenges_completed": 10, "minutes_studied": 300, "topics": ["Python", "SQL", "Statistics"]},
    {"name": "David", "challenges_completed": 3, "minutes_studied": 90, "topics": ["Python", "Geography"]},
    {"name": "Esther", "challenges_completed": 7, "minutes_studied": 210, "topics": ["SQL", "Geography"]},
]
```

### Question 1: Replaying the Activity Feed with `reversed()`

The team wants to display the latest member record first, using the order in which records currently appear in the collection.

1. Use `reversed()` to display the member names in reverse order.
2. Convert the reversed result into a list and display it.
3. Display the original `members` list afterwards. Has it changed?
4. Explain the difference between reversing the order and sorting records.

### Question 2: Opening the Feed with `iter()` and `next()`

The team wants to inspect records one at a time instead of processing the entire collection immediately.

1. Create an iterator from `members` using `iter()`.
2. Use `next()` to retrieve and display the first record.
3. Retrieve and display the next two records, one at a time.
4. Explain what changes in the iterator each time `next()` is called.

### Question 3: Handling the End of the Feed

The team must avoid trying to retrieve records that no longer exist.

1. Create a fresh iterator from `members`.
2. Retrieve records one at a time until all records have been processed.
3. Use the default argument of `next()` to provide a message when no records remain. Do not use exception handling for this question.
4. Demonstrate what is returned when you call `next()` again after the iterator has been exhausted.
5. Explain what iterator exhaustion means.

### Question 4: Processing a Selected Activity Stream

The team wants to generate a stream containing only members who have studied for at least 200 minutes.

1. Create a generator expression for the qualifying member records.
2. Retrieve the first qualifying record using `next()`. (A generator expression already produces an iterator.)
3. Continue retrieving the remaining qualifying records.
4. Explain why consuming a generator or iterator changes what can be retrieved next.

### Question 5: Phase 5 Consolidation Report

The team wants one final report before closing this phase.

Using the supplied records, prepare a report that includes:

1. A list of member names in reverse record order.
2. A numbered list of members, starting from 1, with their challenge counts.
3. A dictionary mapping each member's name to their study time in hours.
4. All distinct learning topics represented in the community.
5. Members who have completed at least seven challenges, ordered from highest to lowest.
6. The total number of challenges completed by the community.
7. Whether every member has studied for at least 90 minutes.

Use the appropriate techniques from Phase 5, including comprehensions, generator expressions, `map()`, `filter()`, `zip()`, `enumerate()`, `sorted()`, `all()`, `sum()`, `reversed()`, `iter()`, and `next()`.

You do not need to force every function into every part of the report. Choose the tools that fit each operation and keep your code readable.

---

## Phase 5 Complete

PY014 concludes **Phase 5 — Pythonic Data Processing**.

The next phase moves from processing collections towards solving string and algorithmic problems. Before starting Phase 6, make sure you can explain the difference between an iterable and an iterator, and why an iterator can be exhausted.

## Coming Next: PY015 — Strings and Character Frequency

Phase 6 begins with **PY015**, where we will move into string-focused problem solving. The main topics will be:

- Advanced string manipulation
- Character frequency problems

You will start analysing and transforming text, then use character counts to solve practical problems. This is the first step towards the anagrams, palindromes, substring, and pattern-matching challenges that follow.
