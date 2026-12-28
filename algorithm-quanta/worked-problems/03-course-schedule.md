# Worked Problem 3: Course Schedule (I and II)

> There are `numCourses` courses labeled `0` to `numCourses - 1`. `prerequisites[i] = [a, b]` means you must take `b` before `a`.
> **I:** Return `true` if you can finish all the courses. **II:** Return an order in which to take them, or `[]` if that's impossible.
> Constraints: `1 <= numCourses <= 2000`, `0 <= prerequisites.length <= 5000`.

---

## Layer 1: Signals

```
INPUT:   integer n + list of PAIRS (a, b)   => pairs = edges => GRAPH
OUTPUT:  I: bool (possible?)   II: an ordering (a sequence)
KEY WORDS: "prerequisites", "before"  => DEPENDENCIES
n:       V <= 2000, E <= 5000
```

The input is a list of pairs, so you're looking at a **graph** even though the problem never says "graph".

## Layer 2: Budget

V + E ≈ 7000. Even O(V·(V+E)) ≈ 1.4·10⁷ would pass, but the natural target is **O(V + E)**.

## Layer 6 (graph variant), done early: define the graph

Define the graph before picking an algorithm.

| Part | Answer |
|------|--------|
| **Nodes** | Courses `0..n-1` |
| **Edges** | `b → a` for every `[a, b]` ("b unlocks a") |
| **Directed / weighted?** | **Directed**, unweighted |
| **Visited** | The in-degree counter acts as "visited" (a node is processed once, when its in-degree reaches 0) |

## Layer 7, steps 2–3: Examples by hand + brute force

- `n=2, [[1,0]]` → take 0, then 1 → `true`, order `[0, 1]`
- `n=2, [[1,0],[0,1]]` → 0 needs 1 and 1 needs 0 → a **cycle** → `false`

Brute force: try every ordering of the courses (n! of them) and check each one. That's impossible at n = 2000. A smarter-seeming brute force: repeatedly scan **all** the courses for one whose prerequisites are all done. That's O(V · (V + E)).

## Layer 4: Repeated work

The repeated scan asks *"which courses have no unfinished prerequisites left?"* again and again, and recomputes each course's remaining-prerequisite count from scratch every time.

→ **Fix:** keep an **in-degree count** per course and update it **incrementally**. When a course finishes, decrement only its neighbors. Any neighbor that hits 0 is ready right away, so keep the ready ones in a **queue**.

## Layer 3: Operations → data structure

| Operation | Structure |
|-----------|-----------|
| "Which courses does finishing `c` unlock?" (relationships) | **Adjacency list** `graph[b] = [a, ...]` |
| "How many prerequisites does `a` still need?" (count per node) | **Array** `indegree[a]` |
| "Give me any course that's ready now" (process in arrival order) | **Queue** (`deque`) |

## Layer 5: Pattern

Dependencies / prerequisites / build order → **topological sort** (Kahn's algorithm, BFS-style). The graph has a valid order **if and only if it has no cycle**, and Kahn's algorithm detects cycles for free: nodes on a cycle never reach in-degree 0.

(An alternative: DFS with three colors, white/gray/black. Reaching a gray node again means there's a cycle. Both are O(V + E). Kahn's algorithm is easier to get right under pressure.)

## Layer 6: Six parts

| Part | Answer |
|------|--------|
| **State** | `graph`, `indegree[]`, `queue` of ready courses, `order` list |
| **Order** | Queue order (any course whose in-degree is 0) |
| **Transition** | Pop `c`, append it to `order`; for each `nxt` in `graph[c]`: `indegree[nxt] -= 1`, and push `nxt` if it hits 0 |
| **Invariant** | Every course in `order` has all its prerequisites earlier in `order`; the queue holds exactly the unfinished courses with in-degree 0 |
| **Stop / base** | Stop when the queue is empty. Base: start the queue with every course that has in-degree 0 |
| **Answer** | If `len(order) == n`, the order is valid (and I returns `true`). Otherwise there's a cycle (return `false` / `[]`) |

**Edge cases:** no prerequisites (every course starts at in-degree 0), a self-loop `[a, a]` (in-degree never reaches 0 → correctly reported as impossible), a disconnected graph (handled, because the queue starts with *all* in-degree-0 nodes).

## Layer 7, steps 8–10: Code, trace, analyze

```python
from collections import deque

def find_order(num_courses: int, prerequisites: list[list[int]]) -> list[int]:
    graph = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    for course, prereq in prerequisites:
        graph[prereq].append(course)     # edge: prereq -> course
        indegree[course] += 1

    queue = deque(c for c in range(num_courses) if indegree[c] == 0)
    order = []
    while queue:
        c = queue.popleft()
        order.append(c)
        for nxt in graph[c]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)

    return order if len(order) == num_courses else []


def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    return len(find_order(num_courses, prerequisites)) == num_courses
```

**Trace `n=4, [[1,0],[2,0],[3,1],[3,2]]`:**

| Step | Pop | order | indegree after | queue |
|------|-----|-------|----------------|-------|
| init | — | [] | [0,1,1,2] | [0] |
| 1 | 0 | [0] | [0,0,0,2] | [1,2] |
| 2 | 1 | [0,1] | [0,0,0,1] | [2] |
| 3 | 2 | [0,1,2] | [0,0,0,0] | [3] |
| 4 | 3 | [0,1,2,3] | — | [] |

`len(order) == 4`, so it's valid.

**Complexity:** O(V + E) time (each node is popped once, each edge decremented once). O(V + E) space.

---

## Quanta takeaways

- **A list of pairs is a graph.** Before choosing an algorithm, write down the nodes, edges, direction, and weights.
- "Prerequisites / before / depends on" → **topological sort**. "Is it possible?" → **is there a cycle?**
- In-degree counts turn "rescan everything" into an **incremental update**, which is the same repeated-work move as every other problem here.

← [Subarray Sum Equals K](02-subarray-sum-equals-k.md) · [Worked problems](README.md)
