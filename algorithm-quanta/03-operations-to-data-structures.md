# Layer 3: Operations → Data Structure

> **Question:** Which operations will my algorithm repeat, and which structure makes them cheap?
> **Output:** the data structure or structures, plus the Python methods you'll call.

## The core idea

**Don't choose a data structure. Choose the operations, and the data structure follows.**

To do it, imagine the brute force and list the verbs it repeats: *"check whether I've seen x"*, *"get the smallest"*, *"remove the oldest"*. Each verb maps to a structure.

## The master table

| Repeated operation (the verb) | Data structure | Python | Cost |
|-------------------------------|----------------|--------|------|
| "Have I seen x?" (membership) | Hash set | `s = set(); x in s; s.add(x)` | O(1) avg |
| "What's stored for key k?" (lookup) | Hash map | `d = {}; d.get(k, default); d[k] = v` | O(1) avg |
| "How many times does x appear?" (frequency) | Counter | `from collections import Counter; c[x] += 1` | O(1) avg |
| "Element at position i" (positional) | Array/list | `a[i]`, `a.append(x)`, `a.pop()` | O(1) (end ops) |
| "Most recent first" (LIFO, undo, nesting) | Stack | `st.append(x); st.pop(); st[-1]` | O(1) |
| "Oldest first" (FIFO, levels, BFS) | Queue | `from collections import deque; q.append(x); q.popleft()` | O(1) |
| "Add/remove at both ends", "max in a sliding window" | (Monotonic) deque | `dq.append`, `dq.appendleft`, `dq.pop`, `dq.popleft` | O(1) |
| "Smallest/largest so far, with inserts" | Heap / priority queue | `import heapq; heappush(h, x); heappop(h); h[0]` | O(log n) push/pop, O(1) peek |
| "Next bigger/smaller than x", "everything in [a, b]" (ordered) | Sorted array + binary search, or balanced BST | `import bisect; bisect_left(a, x)`; `sortedcontainers.SortedList` | O(log n) search |
| "Words with this prefix" | Trie | dict of dicts / `TrieNode` class | O(len(word)) |
| "Are a and b in the same group?", "merge groups" | Union-find (DSU) | `parent` list + `find` / `union` | ~O(1) amortized |
| "Sum of a[l..r]", with no updates | Prefix sums | `pre[i+1] = pre[i] + a[i]`; `pre[r+1] - pre[l]` | O(n) build, O(1) query |
| "Sum of a[l..r]", with updates | Fenwick tree (BIT) / segment tree | custom class | O(log n) both |
| "Who connects to whom" | Adjacency list | `g = defaultdict(list); g[u].append(v)` | O(V + E) space |
| "Insert/delete in the middle, given the node" | Linked list (doubly) | `Node` with `prev`/`next` | O(1) given the node |
| "Key lookup + recency order" (LRU cache) | Hash map + doubly linked list | `OrderedDict` (`move_to_end`, `popitem(last=False)`) | O(1) |

## Decision questions (ask in order)

1. **Do I need to find things by value or key?** Use a hash set or hash map. This is the single most common optimization in interviews.
2. **Do I need things in a particular order?**
   - The order they arrived in → queue (FIFO) or stack (LIFO)
   - By priority, and I only ever need the current best → heap
   - Fully sorted, or "neighbors" of a value → sorted list + `bisect`, or a BST
3. **Do I need ranges?** With no updates, use prefix sums. With updates, use a Fenwick or segment tree.
4. **Are there relationships between items?** Build a graph (adjacency list), or union-find if you only care about group membership.
5. **Do I need strings by prefix?** Use a trie.
6. **Do I need to combine two of these?** Design problems usually mean **hash map + another structure**: LRU = map + linked list, "insert/delete/getRandom" = map + array, LFU = map + map of linked lists.

## Python method quanta (the minimum to know cold)

```python
from collections import Counter, defaultdict, deque, OrderedDict
import heapq, bisect

# hash map with a default value
g = defaultdict(list)           # g[u].append(v)
cnt = Counter("banana")         # cnt['a'] == 3; cnt.most_common(2)

# heap: MIN-heap only. For a max-heap, push -x.
h = []
heapq.heappush(h, (priority, item))   # tuples compare left to right
priority, item = heapq.heappop(h)
heapq.heapify(arr)                     # O(n)
heapq.nlargest(k, arr)                 # O(n log k)

# deque
q = deque([start]); q.append(x); q.popleft(); q.appendleft(x); q.pop()

# binary search on a sorted list
i = bisect.bisect_left(a, x)   # first index with a[i] >= x
j = bisect.bisect_right(a, x)  # first index with a[j] >  x
bisect.insort(a, x)            # O(n) insert! Fine for small inputs; use SortedList for large ones

# ordered dict (LRU)
od = OrderedDict(); od[k] = v; od.move_to_end(k); od.popitem(last=False)
```

## Minimal templates for the less-common structures

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path halving
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True


class Trie:
    def __init__(self):
        self.root = {}

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = True

    def starts_with(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node:
                return False
            node = node[ch]
        return True


class Fenwick:  # 1-indexed internally
    def __init__(self, n):
        self.t = [0] * (n + 1)

    def add(self, i, delta):   # a[i] += delta, i is 0-indexed
        i += 1
        while i < len(self.t):
            self.t[i] += delta
            i += i & -i

    def prefix(self, i):       # sum of a[0..i-1]
        s = 0
        while i > 0:
            s += self.t[i]
            i -= i & -i
        return s
```

---

## Common traps

- **`x in list` is O(n).** Turn the list into a set first if you'll check membership more than once.
- **Using a list as a queue.** `list.pop(0)` is O(n). Use `deque.popleft()`.
- **A heap isn't sorted.** Only `h[0]` is guaranteed to be the minimum. You can't index into it in order.
- **Python has no max-heap.** Push negated values: `heappush(h, -x)`.
- **Unhashable keys.** Lists can't be dict keys. Convert with `tuple(lst)`, or for anagrams use `tuple(sorted(s))` or a 26-count tuple.
- **Choosing a heap when you only need the max of a sliding window.** A monotonic deque does it in O(n) total.

---

## Practice drills

Name the operation, then the structure.

**Drill 1.** "Return the indices of two numbers that add up to target."

<details><summary>Answer</summary>

Repeated operation: "have I seen `target - x`, and where?" That's a lookup by value, so a **hash map from value to index**.
</details>

**Drill 2.** "Design a system that returns the median of all numbers added so far."

<details><summary>Answer</summary>

Repeated: "largest of the lower half" and "smallest of the upper half", with inserts. Use **two heaps**: a max-heap for the low half (negated values) and a min-heap for the high half.
</details>

**Drill 3.** "Given accounts with emails, merge the accounts that share an email."

<details><summary>Answer</summary>

Repeated: "merge groups" and "which group is this in?" Use **union-find** over emails, with a hash map from email to id.
</details>

**Drill 4.** "Validate that a string of `()[]{}` is balanced."

<details><summary>Answer</summary>

Repeated: "match against the most recent unmatched opener". That's LIFO, so a **stack**.
</details>

**Drill 5.** "Many queries: sum of `nums[l..r]`. Array never changes." And the variant: "…but `update(i, val)` is also called."

<details><summary>Answer</summary>

Static: **prefix sums**, O(1) per query. With updates: a **Fenwick or segment tree**, O(log n) per query and update.
</details>

**Drill 6.** "Implement `get(key)`/`put(key, value)` with a capacity; evict the least recently used."

<details><summary>Answer</summary>

Lookup by key → hash map. Reorder and evict the oldest in O(1) → doubly linked list. Together that's an LRU cache, or `OrderedDict` in Python.
</details>

---

Previous: [Layer 2](02-n-to-complexity.md) · Next: [Layer 4: Optimization = remove repeated work](04-optimization-repeated-work.md)
