# Layer 6: The Six Parts of Any Algorithm

> **Question:** What exactly does my loop or recursion do?
> **Output:** six one-line answers. Once you have them, the code is mostly mechanical.

## The core idea

A pattern from [Layer 5](05-clues-to-patterns.md) is only a skeleton. To fill it in without bugs, answer six questions. **Every** algorithm has all six parts, even when some are implicit.

| # | Part | Question | Example (sliding window: longest substring without repeats) |
|---|------|----------|---------------------------------------------------------|
| 1 | **State** | What do I track at each step? | `left`, a map `char → last index`, `best` |
| 2 | **Order** | In what order do I visit things? | `right` goes from 0 to n−1 |
| 3 | **Transition** | How does the state change at each step? | If `s[right]` was seen at index ≥ `left`, set `left = last[s[right]] + 1`; then set `last[s[right]] = right` |
| 4 | **Invariant** | What's always true after each step? | `s[left..right]` has no repeated characters |
| 5 | **Stop / base case** | When do I stop, and what are the trivial cases? | The loop ends at `right = n−1`; an empty string gives 0 |
| 6 | **Answer** | Where's the result? | `best = max(best, right - left + 1)`, updated every step |

> 🔑 **The invariant matters most.** If you can say it in one sentence, the code will be correct. Most off-by-one bugs come from code that breaks the invariant for one step.

---

## Variant: Dynamic Programming (5 parts)

DP is the six parts with stricter names.

| DP part | Question | Example: Coin Change (min coins to make `amount`) |
|---------|----------|--------------------------------------------------|
| **State meaning** | What does `dp[i]` *mean*, in words? | `dp[a]` = the fewest coins that make the amount `a` |
| **Recurrence** | How is `dp[i]` built from smaller states? | `dp[a] = min(dp[a - c] + 1 for c in coins if c <= a)` |
| **Base cases** | Which states are known without the recurrence? | `dp[0] = 0`; every other entry starts at `inf` |
| **Fill order** | Which order guarantees the dependencies are already computed? | `a` from 1 up to `amount` (it depends on smaller `a`) |
| **Answer location** | Which cell holds the answer? | `dp[amount]`, or −1 if it's still `inf` |

```python
def coin_change(coins, amount):
    INF = float("inf")
    dp = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
    return dp[amount] if dp[amount] != INF else -1
```

### How to find the DP state (the hardest quantum)

1. **Picture the last decision.** "The last coin I use is some `c`." What's left over is a smaller version of the same problem: `amount - c`.
2. **The state is what you need to know to make the remaining decisions.** If that's an index, `dp[i]`. If it's an index plus a remaining capacity, `dp[i][cap]`. If it's two string positions, `dp[i][j]`.
3. **Check the size:** the number of states × the work per state must fit your [Layer 2](02-n-to-complexity.md) budget.

| Common DP state shapes | Example problems |
|------------------------|------------------|
| `dp[i]` = answer for the prefix `a[:i]` | Climbing stairs, house robber, decode ways, word break |
| `dp[i][j]` = answer for `a[:i]`, `b[:j]` | Edit distance, LCS, interleaving string |
| `dp[i][j]` = answer for the substring `a[i..j]` | Longest palindromic subsequence, burst balloons (interval DP) |
| `dp[i][w]` = using the first i items with capacity w | 0/1 knapsack, partition equal subset sum |
| `dp[mask]` / `dp[mask][i]` | Traveling salesman, assignment problems (n ≤ 20) |
| `dp[node]` computed from the children (tree DP) | House robber III, diameter, max path sum |

## Variant: Recursion (3 parts)

| Part | Question | Example: max depth of a binary tree |
|------|----------|--------------------------------------|
| **Base** | What's the smallest input I can answer directly? | `node is None` → 0 |
| **Shrink** | What smaller instance(s) do I recurse on? | `node.left`, `node.right` |
| **Combine** | How do the sub-answers become my answer? | `1 + max(left, right)` |

```python
def max_depth(node):
    if node is None:                                      # base
        return 0
    return 1 + max(max_depth(node.left), max_depth(node.right))  # shrink + combine
```

Trust the recursion. Assume the recursive call returns the correct answer for the smaller input, and only check that **combine** is right.

## Variant: Graphs (4 parts)

Before choosing BFS, DFS, Dijkstra, or topo sort, define the graph explicitly. Many problems **hide** the graph.

| Part | Question | Example: Word Ladder (`hit` → `cog`) |
|------|----------|----------------------------------------|
| **Nodes** | What's a node? | A word |
| **Edges** | When are two nodes connected? | The words differ by exactly one letter |
| **Directed / weighted?** | Does direction matter? Do edges have costs? | Undirected, unweighted → BFS |
| **Visited** | How do I avoid revisiting? | A `visited` set of words (or remove words from the dictionary) |

Hidden graphs to recognize: grid cells (4 neighbors), lock combinations (each wheel ±1), word transformations, game states, course prerequisites, currency exchanges, and so on.

---

## Edge-case checklist

Run through this list before you code. Then run it again on your finished code.

| Edge case | Typical bug it catches |
|-----------|------------------------|
| **Empty input** (`[]`, `""`, `None` root) | Index errors, `max()` of an empty sequence |
| **Single element** | Loops that assume two elements; two pointers that never move |
| **Duplicates** | Sets dropping needed counts; duplicate combos in backtracking |
| **Negatives** (and zero) | Sliding-window sums, product sign flips, `max` initialized to 0 instead of `-inf` |
| **Overflow** (other languages) | `mid = (lo + hi) / 2` in Java; products of large ints |
| **Cycles** (graphs/lists) | Infinite loops without a visited set |
| **All elements equal** | Strict vs non-strict comparisons (`<` vs `<=`) in monotonic stacks and binary search |
| **Already sorted / reverse sorted** | Worst-case quickselect; greedy assumptions |
| **Disconnected graph** | Starting BFS/DFS from only one node |
| **k = 0, k > n** | Window or heap size logic |

---

## Common traps

- **A vague DP state.** "dp[i] is the answer up to i" isn't enough. Does it *end at* i, or is it the best *within* the first i? These are different recurrences. (Kadane's uses "ends at i".)
- **Writing the transition before the invariant.** Decide what must stay true first. Then the transition is whatever keeps it true.
- **Forgetting the "un-choose" step in backtracking.** The shared state leaks between branches.
- **Marking visited too late in BFS.** Mark a node when you **enqueue** it, not when you dequeue it, or nodes get added to the queue many times.

---

## Practice drills

Write the six parts (or the matching variant) for each.

**Drill 1.** House Robber: you can't rob two adjacent houses; maximize the total.

<details><summary>Answer</summary>

State meaning: `dp[i]` = the best total using houses `0..i`. Recurrence: `dp[i] = max(dp[i-1], dp[i-2] + a[i])`. Base: `dp[-1] = dp[-2] = 0` (two rolling variables). Fill order: left to right. Answer: `dp[n-1]`.
</details>

**Drill 2.** Number of islands, using DFS.

<details><summary>Answer</summary>

Nodes: the land cells. Edges: 4-directional neighbors that are also land. Undirected, unweighted. Visited: overwrite `'1'` with `'0'`, or keep a set. Order: scan every cell, and start a DFS at each unvisited land cell. Answer: the number of DFS starts.
</details>

**Drill 3.** Binary search for the first index with `a[i] >= x`.

<details><summary>Answer</summary>

State: `lo, hi` (half-open `[lo, hi)`, with `hi = n`). Invariant: the answer is in `[lo, hi]`; everything before `lo` is `< x`; everything from `hi` on is `>= x`. Transition: `mid = (lo+hi)//2`; if `a[mid] < x` then `lo = mid+1`, else `hi = mid`. Stop: `lo == hi`. Answer: `lo` (n if none).
</details>

**Drill 4.** Generate all permutations of distinct numbers.

<details><summary>Answer</summary>

State: `path`, `used[]`. Order: positions 0..n−1. Transition: pick any unused number, recurse, then un-pick. Invariant: `path` has distinct, unused-elsewhere values. Base: `len(path) == n` → record a copy. Answer: the collected list.
</details>

---

Previous: [Layer 5](05-clues-to-patterns.md) · Next: [Layer 7: The interview loop](07-interview-loop.md)
