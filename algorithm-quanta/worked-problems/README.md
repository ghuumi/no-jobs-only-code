# Worked Problems

Each problem goes through all 7 layers. **Before reading each layer's section, cover it and try that layer yourself.** The point is to practice making the decisions, not to read the answers.

| # | Problem | Main quanta it trains |
|---|---------|-----------------------|
| 1 | [Longest Substring Without Repeating Characters](01-longest-substring-without-repeating.md) | Contiguous + longest → sliding window; membership → hash map; invariant-driven window |
| 2 | [Subarray Sum Equals K](02-subarray-sum-equals-k.md) | Why negatives break the window; prefix sums; "complement lookup" with a hash map |
| 3 | [Course Schedule](03-course-schedule.md) | Seeing the hidden graph; dependencies → topological sort; cycle detection |

All final solutions live in [`solutions.py`](solutions.py), together with brute-force versions and randomized tests that compare the two:

```
python algorithm-quanta/worked-problems/solutions.py
```

← Back to the [guide index](../README.md)
