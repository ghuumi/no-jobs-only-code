# Layer 1: Reading Signals

> **Question:** What exactly am I given, and what exactly must I return?
> **Output:** a 4-line "signal card": input shape, input properties, output shape, n.

Most wrong algorithm choices start with a missed signal. The problem statement and its constraints section hide almost every hint you need. This layer is about pulling those hints out on purpose before you start solving.

---

## Quantum 1.1: Input shape

The shape of the input limits what you can do with it.

| Input shape | What it usually invites | Ask yourself |
|-------------|------------------------|--------------|
| Array / list of numbers | Indexing, two pointers, prefix sums, sorting, sliding window | Can I sort it, or does the original order matter? |
| String | Same as arrays, plus character counts and tries | What's the alphabet (26 lowercase letters? ASCII? Unicode)? |
| Two arrays/strings | Two pointers, merging, DP over two indices (`dp[i][j]`) | Do I compare them position by position, or match them? |
| Matrix / grid | BFS/DFS over cells, DP over `(r, c)`, row/col prefix sums | Are the moves 4-directional or 8-directional? Are there blocked cells? |
| Intervals `[start, end]` | Sort by start or end, then sweep; heap of end times | Do touching endpoints count as overlapping? |
| Pairs/edges `(u, v)` | Graph: build an adjacency list, then BFS/DFS/topo/union-find | Directed? Weighted? Can it have cycles? |
| Tree (root node) | DFS (pre/in/post-order), BFS by level | Is it a BST? Is it balanced? Does it have parent pointers? |
| Linked list (head) | Fast/slow pointers, dummy head, reversing in place | Could it have a cycle? Is it singly or doubly linked? |
| Stream / design class | Hash map + something ordered: heap, deque, linked list | Which operations get called, and how often each? |
| Single integer n | Math, bit tricks, recursion/DP over n, binary search on the answer | How big can n be? (Decides O(n) versus O(log n).) |

## Quantum 1.2: Input properties

Each property is a switch. If it's on, certain techniques become legal or illegal.

| Property | When it's present | When it's missing |
|----------|-------------------|-------------------|
| **Sorted** | Binary search, two pointers, merging all become available | Ask whether sorting first is allowed: O(n log n), and it loses the original indices |
| **Duplicates** | Use counters, not sets; skip duplicates when generating combos | Sets work; dedup logic isn't needed |
| **Negatives** | ❌ Sliding window on sums breaks (adding an element can *shrink* the sum). Use prefix sums + hash map | ✅ Sliding window on sums works (the sum only grows as you expand) |
| **Zeros** | Product problems need special handling; a sum can stay the same | — |
| **Bounded values** (e.g. 0 ≤ x ≤ 100, lowercase letters) | Counting array instead of a hash map; counting/bucket sort; the alphabet counts as a constant | Use a hash map |
| **Distinct / unique** | Simpler logic; a value can serve as its own ID | — |
| **Connected / acyclic** (graphs) | A tree: no visited set needed when you track the parent | Need a visited set; may need cycle detection |
| **Values fit in int64** | Python doesn't care. In Java/C++, watch out for overflow on sums and products | — |

## Quantum 1.3: Output shape

What you must **return** often settles the algorithm family by itself.

| Output shape | Typical algorithm family |
|--------------|-------------------------|
| A single number (max, min, longest) | Single pass with a running best; DP; greedy; binary search on the answer |
| True / false (exists? possible?) | Early exit; BFS/DFS reachability; DP over booleans; a set lookup |
| Count of ways | DP (add the counts up), or combinatorics. **Never** enumerate everything |
| Count of subarrays / pairs | Prefix sum + hash map; two pointers; sliding window "at most k" tricks |
| **All** solutions (list every subset/path) | Backtracking/DFS. The output itself can be exponential, so that's fine |
| An index / position | Binary search; hash map from value to index |
| A path / sequence (actual steps) | BFS/Dijkstra with a parent map, or DP with reconstruction |
| A modified structure (in place) | Two pointers, swapping, reversing, a dummy node |
| The k best items | Heap (size k), quickselect, or bucket sort |

> 🔑 **Key rule:** "Count the ways" means **DP**. "List all the ways" means **backtracking**. They look alike but use different algorithms.

## Quantum 1.4: Size of n

Find the constraints (`1 <= n <= 10^5`). They show up in almost every interview problem. If they're missing, **ask**. The size of n is your budget, and [Layer 2](02-n-to-complexity.md) turns it into a target complexity.

---

## The signal card (write this every time)

```
INPUT:   array of ints, unsorted, may contain negatives, n <= 2*10^4
OUTPUT:  count (number of subarrays whose sum == k)
BUDGET:  n^2 = 4*10^8 is too slow -> aim for O(n)
HINTS:   negatives => no sliding window; "subarray sum == k" => prefix sums
```

---

## Common traps

- **Assuming the input is sorted** just because the example happens to be.
- **Missing "contiguous."** *Subarray/substring* means contiguous. *Subsequence* means order is kept but gaps are allowed. *Subset* means any choice. Each one leads to a different algorithm family.
- **Ignoring negatives**, then using a sliding window that silently gives wrong answers.
- **Treating "count" as "list"**, which turns a polynomial DP into exponential enumeration.

---

## Practice drills

Write the signal card for each. Then expand the answer.

**Drill 1.** "Given an array of integers `nums` (−10⁴ ≤ nums[i] ≤ 10⁴, n ≤ 10⁵), return the maximum sum of any contiguous subarray."

<details><summary>Answer</summary>

Input: array, unsorted, **has negatives**. Output: a single number. Contiguous. n = 10⁵, so aim for O(n). Negatives rule out a simple window, which points to Kadane's algorithm (DP: best sum ending here).
</details>

**Drill 2.** "Given a list of words and a list of prefixes (each up to 10⁴), return for each prefix how many words start with it."

<details><summary>Answer</summary>

Input: two lists of strings. Output: one count per query. The repeated query is "how many words start with this prefix?", which is a **trie** with a count stored at each node.
</details>

**Drill 3.** "Given `n` (1 ≤ n ≤ 45), return how many distinct ways you can climb n stairs taking 1 or 2 steps."

<details><summary>Answer</summary>

Input: a single integer. Output: a **count of ways**, so DP (`ways(n) = ways(n-1) + ways(n-2)`), not enumeration. n is small, but enumerating would still be about 2^45.
</details>

**Drill 4.** "Given a grid of '1' (land) and '0' (water), return the number of islands."

<details><summary>Answer</summary>

Input: a grid, 4-directional moves. Output: a count of connected components. Use DFS/BFS flood fill or union-find.
</details>

**Drill 5.** "Return all possible subsets of a list of distinct integers (n ≤ 10)."

<details><summary>Answer</summary>

Output: **all** solutions. n ≤ 10, so 2^10 = 1024 is tiny. Use backtracking.
</details>

---

Next: [Layer 2: n → target complexity](02-n-to-complexity.md)
