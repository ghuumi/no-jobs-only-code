# Cheat Sheet: Algorithm Quanta on One Page

**Loop:** Clarify → 2 examples by hand → Brute force + O → Repeated work → DS from operations → Name pattern → Six parts → Code → Trace → Analyze

## 1 · Signals ([more](01-reading-signals.md))
| Look for | It implies |
|---|---|
| Sorted | Binary search, two pointers |
| Negatives | ❌ sliding window on sums → prefix sum + hash map |
| Duplicates | Counter, not set; skip dups in backtracking |
| Bounded values / alphabet | Counting array, bucket sort |
| Contiguous (subarray/substring) | Window / prefix sums. *Subsequence* → DP. *Subset* → backtracking / DP |

**Output:** count ways → **DP** · list all → **backtracking** · bool → early exit / reachability · k best → heap · path → BFS + parent map

## 2 · n → budget ([more](02-n-to-complexity.md))
| n | ≤12 | ≤25 | ≤500 | ≤5,000 | ≤10⁶ | >10⁸ |
|---|---|---|---|---|---|---|
| Target | n! | 2ⁿ | n³ | n² | n log n / n | log n / 1 |

About 10⁸ simple ops/sec (Python ~10⁷). A `while` inside a `for` where the pointer only moves forward is still O(n).

## 3 · Operation → data structure ([more](03-operations-to-data-structures.md))
| Operation | DS | Operation | DS |
|---|---|---|---|
| seen x? | `set` | key → value | `dict` |
| frequency | `Counter` | position i | `list` |
| LIFO / nesting | stack (`list`) | FIFO / levels | `deque` |
| both ends / window max | monotonic `deque` | repeated min/max + inserts | `heapq` |
| ordered / predecessor / range | sorted list + `bisect` / BST | prefix of strings | trie |
| merge groups / connected? | union-find | static range sum | prefix sums |
| dynamic range sum | Fenwick / segment tree | relationships | adjacency list |
| O(1) middle delete with handle | doubly linked list | LRU | `dict` + DLL (`OrderedDict`) |

## 4 · Repeated work → fix ([more](04-optimization-repeated-work.md))
| Waste | Fix |
|---|---|
| re-searching for a value | hash map |
| re-summing ranges | prefix sums / sliding window |
| re-solving subproblems | memo / DP |
| re-finding min/max | heap / monotonic deque |
| linear scan of sorted data | binary search |
| all pairs in sorted data | two pointers |
| dead branches | prune (sort first) |
| next greater/smaller | monotonic stack |

## 5 · Clue → pattern ([more](05-clues-to-patterns.md))
| Clue | Pattern |
|---|---|
| contiguous + longest/shortest/at most k | sliding window |
| sorted / pairs / in place | two pointers |
| subarray sum = k | prefix sum + hash map |
| sorted, or "min value that works" | binary search (on the answer) |
| fewest steps / unweighted / levels | BFS |
| all paths / combos / perms / subsets | DFS / backtracking |
| count ways / min-max cost, dependent choices | DP |
| intervals / scheduling, safe local choice | sort + greedy |
| top K / kth / merge K | heap |
| dependencies / prerequisites | topological sort |
| weighted shortest path | Dijkstra |
| brackets / prev-next greater | stack / monotonic stack |
| components / same group | union-find / DFS |

## 6 · Six parts ([more](06-six-parts-of-an-algorithm.md))
**State · Order · Transition · Invariant · Stop/Base · Answer**
- **DP:** state meaning · recurrence · base cases · fill order · answer location
- **Recursion:** base · shrink · combine
- **Graph:** nodes · edges · directed/weighted? · visited
- **Edge cases:** empty · single · duplicates · negatives · overflow · cycles · all equal · disconnected · k=0/k>n

## Python quanta
```python
from collections import Counter, defaultdict, deque, OrderedDict
import heapq, bisect
from functools import cache
heapq.heappush(h, (-x, i))         # max-heap via negation
bisect.bisect_left(a, x)           # first index with a[i] >= x
q.popleft()                        # never list.pop(0)
```
