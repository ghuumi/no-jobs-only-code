# Layer 5: Problem Clues → Pattern

> **Question:** Which known template does this problem fit?
> **Output:** a named pattern plus its code skeleton, which you then fill in during [Layer 6](06-six-parts-of-an-algorithm.md).

## The core idea

Interview problems reuse about 15 patterns. Each one has **trigger words** in the problem statement. Learn the triggers and you can name the pattern within a minute or two.

## The clue table

| Clue words / shape | Pattern | Why this pattern fits |
|--------------------|---------|-----------------------|
| **Contiguous** subarray/substring + **longest / shortest / at most k** | Sliding window | The window's validity changes in one direction as it grows |
| **Sorted** input, **pairs/triplets**, **in place**, palindrome | Two pointers | Sorted order tells you which pointer to move |
| **Subarray sum = k** (or divisible by k), negatives allowed | Prefix sum + hash map | `sum(l..r) = pre[r] - pre[l-1]`, so look up the complement |
| Sorted, **or** "minimum/maximum value that works" | Binary search (on index **or on the answer**) | A monotonic yes/no predicate |
| **Fewest steps**, unweighted shortest path, **level by level** | BFS | BFS reaches nodes in order of distance |
| **All** paths / combinations / permutations / subsets | DFS / backtracking | You must list the possibilities, so explore and undo |
| **Count ways**, **min/max cost**, choices affect later choices | Dynamic programming | Overlapping subproblems + optimal substructure |
| Intervals, scheduling, "max number of non-overlapping", where a safe local choice exists | Sort + greedy | An exchange argument shows the local choice is safe |
| **Top K**, **kth** largest, **merge K** sorted | Heap | Keep only the k best, or the current front of each list |
| **Dependencies**, prerequisites, build order | Topological sort | Process nodes whose in-degree is 0 |
| **Weighted** shortest path (non-negative weights) | Dijkstra (heap) | Always expand the closest frontier node first |
| Brackets, nesting, **previous/next greater or smaller** | Stack / monotonic stack | The most recent unresolved item is the one that matters |
| **Connected components**, "same group", redundant edge | Union-find or DFS | Group membership |
| Linked list: cycle, middle, kth from the end | Fast/slow pointers | The speed difference reveals the structure |
| Tree: path sums, depth, LCA, validate | DFS recursion (post-order usually) | Each node's answer comes from its children's |
| Prefix of strings, autocomplete, word search on a board | Trie | Shared prefixes |
| "Subsets" with n ≤ 20 needing an optimum | Bitmask DP | 2ⁿ states fit in the budget |

> 🔑 **When two patterns both seem to fit, let Layers 1–2 decide.** Negatives knock out the sliding window. n ≤ 20 allows exponential. Count-only output points to DP rather than backtracking.

---

## Pattern skeletons

Each skeleton is the minimal code shape. Problems change what goes into the marked slots.

### Sliding window (variable size)
```python
left = 0
state = ...                      # SLOT: counts / last index / sum
best = 0
for right, x in enumerate(a):
    add x to state
    while window is invalid:     # SLOT: the condition
        remove a[left] from state
        left += 1
    best = max(best, right - left + 1)
```

### Two pointers (opposite ends, sorted)
```python
lo, hi = 0, len(a) - 1
while lo < hi:
    if good(a[lo], a[hi]): record; lo += 1; hi -= 1
    elif need_bigger: lo += 1
    else: hi -= 1
```

### Prefix sum + hash map
```python
count = {0: 1}                   # empty prefix
pre = ans = 0
for x in a:
    pre += x
    ans += count.get(pre - k, 0) # earlier prefixes that make a sum of k
    count[pre] = count.get(pre, 0) + 1
```

### Binary search on the answer
```python
lo, hi = MIN_POSSIBLE, MAX_POSSIBLE
while lo < hi:                   # find the smallest value where feasible() is True
    mid = (lo + hi) // 2
    if feasible(mid): hi = mid
    else: lo = mid + 1
return lo
```

### BFS (shortest steps)
```python
from collections import deque
q = deque([start]); dist = {start: 0}
while q:
    u = q.popleft()
    if u == goal: return dist[u]
    for v in neighbors(u):
        if v not in dist:
            dist[v] = dist[u] + 1
            q.append(v)
return -1
```

### Backtracking (choose / explore / un-choose)
```python
res, path = [], []
def dfs(i):
    if done(i): res.append(path[:]); return
    for choice in choices(i):
        if not valid(choice): continue      # prune
        path.append(choice)                  # choose
        dfs(next_index(i, choice))           # explore
        path.pop()                           # un-choose
dfs(0)
```

### DP (top-down, then convert to bottom-up if needed)
```python
from functools import cache
@cache
def f(state):
    if base_case(state): return base_value
    return best_of(f(smaller) for smaller in transitions(state))
```

### Sort + greedy (intervals: max non-overlapping)
```python
intervals.sort(key=lambda iv: iv[1])        # sort by END time
count, end = 0, float("-inf")
for s, e in intervals:
    if s >= end:
        count += 1; end = e
```

### Heap: top K
```python
import heapq
h = []
for x in a:
    heapq.heappush(h, x)
    if len(h) > k: heapq.heappop(h)          # min-heap of size k holds the k largest
return h[0]                                  # kth largest
```

### Topological sort (Kahn's algorithm)
```python
from collections import deque, defaultdict
g = defaultdict(list); indeg = [0] * n
for u, v in edges: g[u].append(v); indeg[v] += 1
q = deque(i for i in range(n) if indeg[i] == 0); order = []
while q:
    u = q.popleft(); order.append(u)
    for v in g[u]:
        indeg[v] -= 1
        if indeg[v] == 0: q.append(v)
has_cycle = len(order) < n
```

### Dijkstra
```python
import heapq
dist = {src: 0}; h = [(0, src)]
while h:
    d, u = heapq.heappop(h)
    if d > dist.get(u, float("inf")): continue   # stale entry
    for v, w in g[u]:
        nd = d + w
        if nd < dist.get(v, float("inf")):
            dist[v] = nd; heapq.heappush(h, (nd, v))
```

### Monotonic stack (next greater)
```python
res = [-1] * n; st = []
for i, x in enumerate(a):
    while st and a[st[-1]] < x:
        res[st.pop()] = x
    st.append(i)
```

### Fast / slow pointers
```python
slow = fast = head
while fast and fast.next:
    slow, fast = slow.next, fast.next.next
    if slow is fast: return True   # cycle
return False                        # (when the loop ends without a cycle, slow is the middle)
```

---

## Disambiguation quanta (the confusing pairs)

| Confusing pair | How to tell them apart |
|----------------|------------------------|
| Sliding window **vs** prefix sum + hash map | Are all values non-negative? Then a window works. If negatives can appear, use prefix sums. "Exactly k" with a window means `atMost(k) - atMost(k-1)` |
| BFS **vs** DFS | Need the **shortest / fewest** steps? BFS. Need **all** paths, or just reachability? DFS (simpler) |
| BFS **vs** Dijkstra | Weights all equal (or missing)? BFS. Different non-negative weights? Dijkstra. Weights only 0/1? 0-1 BFS with a deque |
| DP **vs** greedy | Can you prove the local choice is always safe (exchange argument)? Greedy. Can a counterexample beat the greedy choice? DP |
| DP **vs** backtracking | Count or optimize → DP. List everything → backtracking |
| Heap **vs** sort | All the data up front, sorted once → sort. Data arriving over time, or only the k best needed → heap |
| Union-find **vs** DFS for components | Edges arrive over time, or you need "are these connected?" queries → union-find. A static graph → either works |

---

## Practice drills

Name the pattern from the clues.

**Drill 1.** "Minimum window substring: the smallest substring of `s` that contains all the characters of `t`."

<details><summary>Answer</summary>

Contiguous + shortest + a validity condition → **sliding window** with a counter of needed characters.
</details>

**Drill 2.** "Given a sorted array, return the squares, also sorted."

<details><summary>Answer</summary>

Sorted + build output → **two pointers** from both ends. The largest square is at one of the ends.
</details>

**Drill 3.** "Minimum number of moves for a knight to reach (x, y)."

<details><summary>Answer</summary>

Fewest steps, unweighted → **BFS**.
</details>

**Drill 4.** "Number of distinct ways to decode a digit string ('1'→A … '26'→Z)."

<details><summary>Answer</summary>

Count ways, and choices depend on earlier ones → **DP** over the prefix length.
</details>

**Drill 5.** "Find the kth largest element in a stream."

<details><summary>Answer</summary>

Kth largest → a **min-heap of size k**.
</details>

**Drill 6.** "Ship packages within D days; return the minimum ship capacity."

<details><summary>Answer</summary>

"Minimum value that works" + a monotonic predicate → **binary search on the answer**. The feasibility check is a greedy simulation.
</details>

**Drill 7.** "Given `numCourses` and prerequisite pairs, can you finish all the courses?"

<details><summary>Answer</summary>

Dependencies → **topological sort**. You can finish exactly when there's no cycle. See [worked problem 3](worked-problems/03-course-schedule.md).
</details>

---

Previous: [Layer 4](04-optimization-repeated-work.md) · Next: [Layer 6: The six parts of any algorithm](06-six-parts-of-an-algorithm.md)
