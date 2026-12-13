# PYTHON CHALLENGE #016

**Challenge ID:** PY016  
**Phase 6:** Strings & Algorithms  
**Difficulty:** Intermediate  
**Challenge Type:** Practical Application  
**Deadline:** Sunday, 20 December 2026, at 8:00 PM EAT

**Topics Covered:**
- Anagram detection
- Palindrome checking

## The Word Puzzle Validator

A word-game development team is testing a new puzzle feature. The feature needs to identify pairs of words that contain the same letters and determine whether submitted words or phrases read the same forwards and backwards.

The team has provided sample entries for testing.

### Anagram pairs

```python
anagram_pairs = [
    ("listen", "silent"),
    ("Dormitory", "Dirty room!!"),
    ("school master", "The classroom"),
    ("hello", "world"),
    ("conversation", "Voices rant on")
]
```

### Palindrome candidates

```python
palindrome_candidates = [
    "racecar",
    "Never odd or even",
    "A man, a plan, a canal: Panama!",
    "Python",
    "Was it a car or a cat I saw?",
    "Level"
]
```

Develop a programme that processes these entries and produces the following:

## Requirements

1. Prepare the text entries for comparison so that differences in letter casing, spaces, and punctuation do not affect the results.
2. Check every pair in `anagram_pairs` and report whether the two entries are anagrams.
3. Check every entry in `palindrome_candidates` and report whether it is a palindrome.
4. Display the original entries alongside their results.
5. Provide a summary showing the total number of anagram pairs, how many were identified as anagrams, the total number of palindrome candidates, and how many were identified as palindromes.

## Mandatory Concepts

Your solution MUST appropriately demonstrate:

1. `lower()` for consistent letter casing.
2. `isalnum()` for identifying characters that should be retained during normalization.
3. Iteration through strings and their individual characters.
4. `join()` to construct normalized text.
5. `sorted()` to compare the character composition of anagram candidates.
6. String slicing with a step of `-1` to check palindrome candidates.
7. Functions with parameters and return values to organize and reuse your checks.

**Passing condition:** Every mandatory concept must be meaningfully and correctly applied to solve the requirements. Merely including a concept in the code is insufficient. A solution that produces correct results while bypassing any mandatory concept does not pass.

---

## Coming Next: PY017 — Substrings and Pattern Matching

- Substrings
- Pattern matching
