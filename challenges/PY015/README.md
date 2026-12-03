# PYTHON CHALLENGE #015

**Challenge ID:** PY015  
**Phase 6:** Strings & Algorithms  
**Difficulty:** Intermediate  
**Challenge Type:** Practical Application  
**Deadline:** Sunday, 13 December 2026, at 8:00 PM EAT

**Topics Covered:**
- Advanced string manipulation
- Character frequency

## The Customer Feedback Analyzer

A customer support team receives feedback through an online platform. Unfortunately, customers submit their comments inconsistently, making it difficult to analyze the feedback.

The team wants a programme that standardizes the submissions and generates a character analysis report.

You are provided with the following feedback:

```python
feedback = [
    "  Python is AMAZING!  ",
    "I love learning Python. ",
    "PYTHON makes data analysis easier!",
    " Learning to code is amazing. "
]
```

Develop a programme that processes the feedback and produces the following:

## Requirements

1. Produce a cleaned version of every feedback entry, ensuring consistent casing and spacing.
2. Combine all cleaned feedback into one continuous body of text.
3. Generate a frequency report for every alphabetic character in the combined text. Ignore spaces, numbers and punctuation.
4. Identify the most frequently occurring character(s) and their respective frequencies. Account for situations where multiple characters share the highest frequency.
5. Display the total number of alphabetic characters analyzed.
6. Present the results in a clear, readable format.

## Mandatory Concepts

Your solution MUST appropriately demonstrate:

1. `strip()`, `lower()`, `split()` and `join()`.
2. `isalpha()`.
3. Iteration through strings and individual characters.
4. Dictionary creation and updating.
5. Dictionary `get()`.

**Passing condition:** All mandatory concepts must be meaningfully and correctly applied to solve the problem. Merely including a concept in the code is insufficient. A solution that produces the correct output without appropriately applying the mandatory concepts does not pass.

---

## Coming Next: PY016 — Anagrams and Palindromes

- Anagram detection
- Palindrome checking
