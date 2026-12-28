# Layer 2: n → Target Complexity

> **Question:** How fast does my solution need to be?
> **Output:** a complexity budget, such as "O(n log n) or better", that rules most algorithms out before you start.

## The core fact

A typical judge, or an interviewer's mental model, allows roughly **10⁸ simple operations per second** (Python is closer to 10⁷). So **plug n into a complexity and check whether the result is ≲ 10⁸**.

## The table (memorize this)

| Max n | Target complexity | What usually achieves it |
|-------|-------------------|--------------------------|
| ≤ 10–12 | O(n!) | Permutations, brute-force orderings |
| ≤ 20–25 | O(2ⁿ) / O(2ⁿ · n) | Subsets, backtracking, bitmask DP |
| ≤ 50–100 | O(n⁴) | Rare; nested DP over pairs of pairs |
| ≤ ~500 | O(n³) | Interval DP, Floyd–Warshall, triple loops |
| ≤ ~5,000 | O(n²) | DP over two indices, all pairs, simple nested loops |
| ≤ 10⁵ – 10⁶ | O(n log n) or O(n) | Sorting, heap, binary search inside a loop, hashing, two pointers, sliding window |
| ≤ 10⁸ | O(n) with a tiny constant | A single simple pass, sometimes in place |
| > 10⁸ (e.g. 10⁹, 10¹⁸) | O(log n) or O(1) | Binary search (often **on the answer**), math, fast exponentiation, bit tricks |

## How to use it

1. Read n (and any other sizes: `m`, `k`, value range `V`).
2. Find the **slowest acceptable** row. That's your budget.
3. Throw out every approach slower than that. Brute force is still worth *saying aloud*, but you know up front it isn't the final answer.

### Multiple variables

Plug them all in. For a grid with `m, n ≤ 200`, `m·n = 4·10⁴`, so even `O((mn) log(mn))` is fine. If `n ≤ 10⁵` and `k ≤ 10`, then `O(n·k)` is fine but `O(n²)` isn't.

### The value range can be the "n"

If the values are bounded (say `0 ≤ x ≤ 10⁴`), an `O(V)` counting array or `O(n log V)` binary search on value can beat an `O(n log n)` sort, or work when the indices don't help.

## What each complexity "feels like" in code

| Complexity | Code shape |
|-----------|------------|
| O(1) | Formula, hash lookup, array index |
| O(log n) | Halving loop: `while lo < hi`, or recursion on n/2 |
| O(n) | One loop. Or two pointers that each only move forward (total ≤ 2n steps) |
| O(n log n) | Sort, then loop. Or a loop with a heap push/pop or binary search inside |
| O(n²) | Two nested loops over the input |
| O(2ⁿ) | Each element is in or out (recursion with 2 branches, depth n) |
| O(n!) | Try every ordering (recursion with n, n−1, n−2… branches) |

> 🔑 **Amortized trap:** a `while` loop inside a `for` loop is **not** automatically O(n²). If the inner pointer only ever moves forward (sliding window, monotonic stack), the total work is O(n). Count how many times each element is **added and removed**, not the loop nesting.

## Space budget

Usually ≤ about 10⁷ ints is fine. An `n × n` table at n = 10⁵ is 10¹⁰ cells, which is impossible, so 2-D DP needs n ≤ about 5,000 (or rolling arrays).

## Recursion depth (Python-specific)

Python's default recursion limit is ~1000. For DFS over 10⁵ nodes, **use an explicit stack**, or call `sys.setrecursionlimit` and mention the risk.

---

## Common traps

- Saying "O(n)" when you call `list.pop(0)`, `x in list`, or `s[i:j]` inside the loop. Each of those is O(n) on its own. Use `deque.popleft`, a set, and indices instead.
- Forgetting that sorting costs O(n log n). It's still usually within budget.
- Optimizing past the budget. If n ≤ 500, a clean O(n³) beats a buggy O(n log n).

---

## Practice drills

**Drill 1.** n ≤ 15, "find the minimum cost to visit all cities."

<details><summary>Answer</summary>

2^15 · 15² ≈ 7·10⁶, which fits. Use **bitmask DP** (Traveling Salesman, Held–Karp). n! = 1.3·10¹² is far too slow.
</details>

**Drill 2.** n ≤ 10⁵, "for each element find the next greater element to its right."

<details><summary>Answer</summary>

O(n²) = 10¹⁰ is too slow. You need O(n) or O(n log n), which means a **monotonic stack**: O(n) amortized.
</details>

**Drill 3.** "Find the smallest x such that x² ≥ N, where N ≤ 10¹⁸."

<details><summary>Answer</summary>

Even O(√N) = 10⁹ is too slow. Use **binary search on x**: O(log N) ≈ 60 steps.
</details>

**Drill 4.** Two strings, each with length ≤ 1000, "minimum edits to turn one into the other."

<details><summary>Answer</summary>

1000 × 1000 = 10⁶, so O(n·m) DP over `(i, j)` fits (edit distance).
</details>

**Drill 5.** What's the true complexity?

```python
j = 0
for i in range(n):
    while j < n and ok(i, j):
        j += 1
```

<details><summary>Answer</summary>

O(n). `j` only moves forward and never resets, so the inner loop runs at most n times **in total**.
</details>

---

Previous: [Layer 1](01-reading-signals.md) · Next: [Layer 3: Operations → data structure](03-operations-to-data-structures.md)
