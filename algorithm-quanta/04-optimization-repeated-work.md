# Layer 4: Optimization = Remove Repeated Work

> **Question:** What does my brute force compute again and again?
> **Output:** the trick that computes it once.

## The core idea

You don't need to be clever to find an optimal solution. You need to **name the waste**.

1. Write (or describe) the brute force.
2. Point at the part that recomputes something it already knew.
3. Look that waste up in the table below.

Almost every "aha" in interview problems is one row of this table.

## The table

| Repeated work you see in brute force | Fix | Typical gain |
|--------------------------------------|-----|--------------|
| Searching the array again for a value or complement | **Hash map / set** of what you've seen | O(n²) → O(n) |
| Re-summing overlapping ranges | **Prefix sums** (any ranges) or a **sliding window** (moving range) | O(n²) → O(n) |
| Solving the same subproblem again (overlapping recursion) | **Memoization / DP** | O(2ⁿ) → O(n·something) |
| Re-finding the min/max after every change | **Heap** (arbitrary inserts) or **monotonic deque** (window) | O(n·k) → O(n log k) / O(n) |
| Scanning sorted data linearly | **Binary search** | O(n) → O(log n) |
| Checking every pair in sorted data | **Two pointers** from both ends | O(n²) → O(n) |
| Exploring branches that can't lead to a valid answer | **Pruning** (often after sorting) | Exponential, but much smaller |
| Looking left/right for the next greater/smaller element | **Monotonic stack** | O(n²) → O(n) |
| Recomputing a string or array comparison per character | **Rolling hash / KMP / Z-function** | O(n·m) → O(n + m) |
| Re-traversing a graph to ask "connected?" | **Union-find** | O(V+E) per query → ~O(1) |
| Sorting again after each insertion | **Heap** or a **sorted container** | O(n log n) per op → O(log n) |

## Before/after quanta

### Hash map replaces a search
```python
# Brute: O(n^2). For each x, search again for target - x.
for i in range(n):
    for j in range(i + 1, n):
        if a[i] + a[j] == target: return [i, j]

# Fix: remember what you've seen. O(n).
seen = {}
for i, x in enumerate(a):
    if target - x in seen: return [seen[target - x], i]
    seen[x] = i
```

### Prefix sums replace re-summing
```python
# Brute: sum(a[l:r+1]) for each query. O(n) per query.
pre = [0]
for x in a: pre.append(pre[-1] + x)
range_sum = lambda l, r: pre[r + 1] - pre[l]   # O(1)
```

### Sliding window replaces re-summing a moving range
```python
# Max sum of any window of size k. O(n) instead of O(n*k).
window = sum(a[:k]); best = window
for i in range(k, n):
    window += a[i] - a[i - k]   # add the new element, drop the old one
    best = max(best, window)
```

### Memo replaces re-solving
```python
from functools import cache

@cache                     # without this, fib is O(2^n). With it, O(n).
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
```

### Monotonic stack replaces looking right again
```python
# Next greater element for each index. O(n) amortized.
res = [-1] * n
stack = []                       # indices; their values decrease from bottom to top
for i, x in enumerate(a):
    while stack and a[stack[-1]] < x:
        res[stack.pop()] = x     # x is the next greater for that index
    stack.append(i)
```

### Two pointers replace checking every pair (sorted input)
```python
lo, hi = 0, n - 1
while lo < hi:
    s = a[lo] + a[hi]
    if s == target: return [lo, hi]
    if s < target: lo += 1        # need a bigger sum
    else: hi -= 1                 # need a smaller sum
```

## How to spot the waste: three questions

1. **"What does the inner loop compute, and does that change much between outer iterations?"** If it barely changes (a window that slides by one), update it incrementally.
2. **"Does my recursion call itself with the same arguments twice?"** Draw two levels of the recursion tree. If you see repeats, memoize.
3. **"Am I asking a lookup-style question with a loop?"** ("Is there an x such that…") Store the answers in a hash map or set ahead of time.

## Trade space for time

Nearly every fix above spends **O(n) extra memory** to save a factor of n in time. In interviews, that trade is almost always acceptable. Say it out loud: *"I'll use O(n) extra space for the hash map to bring this down to O(n) time."*

---

## Common traps

- **Memoizing when the state isn't hashable or doesn't fully describe the subproblem.** If the result depends on something outside the arguments (a mutated list, say), the memo returns wrong answers.
- **Using a sliding window when expanding the window doesn't move the condition in one direction** (for example, sums with negative numbers). Use prefix sums + a hash map instead.
- **Binary search on data that isn't sorted or monotonic.** It needs a yes/no predicate that flips exactly once.

---

## Practice drills

For each brute force, name the repeated work and the fix.

**Drill 1.** For every subarray, compute its sum and count the ones equal to k. (O(n³), or O(n²) with a running sum.)

<details><summary>Answer</summary>

Repeated: re-summing, and searching for a matching start. Fix: **prefix sums + a hash map** of prefix counts. Look up `pre - k` as you go: O(n). See [worked problem 2](worked-problems/02-subarray-sum-equals-k.md).
</details>

**Drill 2.** For each window of size k, call `max(window)`.

<details><summary>Answer</summary>

Repeated: re-finding the max. Fix: a **monotonic decreasing deque** of indices, O(n). (A heap with lazy deletion gives O(n log n).)
</details>

**Drill 3.** Recursively count the paths in a grid from the top-left to the bottom-right, moving right or down.

<details><summary>Answer</summary>

Repeated: `paths(r, c)` gets computed many times. Fix: **DP/memo** over `(r, c)`, O(m·n).
</details>

**Drill 4.** For each daily temperature, scan forward to find the next warmer day.

<details><summary>Answer</summary>

Repeated: scanning forward again. Fix: a **monotonic stack** of indices still waiting for a warmer day, O(n).
</details>

**Drill 5.** "Find the minimum eating speed so Koko finishes all the piles in h hours." Brute force tries every speed from 1 to max(pile).

<details><summary>Answer</summary>

Repeated: testing speeds one at a time, even though feasibility is **monotonic** (if speed s works, s+1 works too). Fix: **binary search on the answer**, O(n log max).
</details>

---

Previous: [Layer 3](03-operations-to-data-structures.md) · Next: [Layer 5: Problem clues → pattern](05-clues-to-patterns.md)
