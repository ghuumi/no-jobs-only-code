# Layer 7: The Interview Loop

> **Question:** How do I run Layers 1–6 live, out loud, under pressure?
> **Output:** a 10-step script you follow the same way every time, so nerves don't decide what you do.

## The loop

| Step | Do | Layer | Say out loud (example) |
|------|----|-------|------------------------|
| 1 | **Clarify** input, output, constraints, and edge cases | [1](01-reading-signals.md) | "Can the array have negatives? What's the max n? What should I return if nothing's found?" |
| 2 | **Work 2 examples by hand**: one normal, one edge case | 1 | "For `[1,2,3]`, k=3, there are 2 subarrays: `[1,2]` and `[3]`. For `[]`, the answer is 0." |
| 3 | **State the brute force + its complexity** | [2](02-n-to-complexity.md) | "Brute force checks every subarray: O(n²). With n up to 10⁵ that's too slow, so I'm aiming for O(n) or O(n log n)." |
| 4 | **Find the repeated work** | [4](04-optimization-repeated-work.md) | "The brute force recomputes sums of overlapping ranges, and it searches for a matching start each time." |
| 5 | **Pick the data structure from the operations** | [3](03-operations-to-data-structures.md) | "I need 'how many earlier prefixes equal X?', which is a lookup by key, so a hash map from prefix sum to count." |
| 6 | **Name the pattern** | [5](05-clues-to-patterns.md) | "This is the prefix sum + hash map pattern. Sliding window won't work because of the negatives." |
| 7 | **Write the six parts** (as comments, or aloud) | [6](06-six-parts-of-an-algorithm.md) | "State: running prefix and counts. Order: left to right. Transition: add x; add `count[pre-k]` to the answer; record pre. Invariant: counts holds every prefix *before* this index…" |
| 8 | **Code it** | — | Write clean code with clear names. Narrate as you go. |
| 9 | **Trace** an example through the code, line by line | 6 | "pre=1, count={0:1}, look up -2 → 0 …" Catch bugs before the interviewer does. |
| 10 | **Analyze time and space** and mention alternatives | 2 | "O(n) time, O(n) space for the map. If all values were positive, a sliding window would use O(1) space." |

```mermaid
flowchart LR
    C[Clarify] --> E[2 examples] --> B[Brute force + O] --> R[Repeated work]
    R --> D[Data structure] --> P[Pattern] --> S[Six parts] --> K[Code] --> T[Trace] --> A[Analyze]
```

## Why this order works

- **Steps 1–3 cost very little and prevent the most expensive mistake**, which is solving the wrong problem.
- **The brute force (step 3) is required, not optional.** Steps 4–6 are *derived from it*. Repeated work only exists relative to some baseline.
- **Steps 4 → 5 → 6 are the "which algorithm do I pick" moment, split into three small decisions** instead of one big leap.
- **Step 7 before step 8** means you never code with an unclear invariant.
- **Step 9 catches about 80% of bugs**, and it shows the interviewer you verify your own work.

## When you're stuck

| Where you're stuck | What to do |
|--------------------|------------|
| Can't find the brute force | Simplify: try n = 1, 2, 3 by hand. Solve a smaller version (one query, k = 1, no constraint) |
| Have the brute force, can't optimize | Point at the innermost loop and ask what it recomputes ([Layer 4 table](04-optimization-repeated-work.md#the-table)) |
| Two patterns seem to fit | Use the [disambiguation table](05-clues-to-patterns.md#disambiguation-quanta-the-confusing-pairs) and re-check the signals (negatives? n? count vs list?) |
| Can't define the DP state | Picture the **last decision**. What do you need to know to make the remaining ones? |
| Can't see a graph | Ask "what's a node? when are two connected?" Grids, words, and states are all graphs |
| Code is buggy | Re-state the invariant. Find the line where it breaks. Check the [edge-case list](06-six-parts-of-an-algorithm.md#edge-case-checklist) |
| Totally blank | Say so, and **do step 2 by hand out loud**. The algorithm you use by hand is usually the brute force, and sometimes it's the optimal one |

## Rough time split (45-minute round)

| Phase | Share |
|-------|-------|
| Steps 1–3 (understand + brute force) | ~20% |
| Steps 4–7 (design) | ~25% |
| Step 8 (code) | ~35% |
| Steps 9–10 (trace + analyze) + follow-ups | ~20% |

## Communication quanta

- **Think in public.** Silence reads as stuck. Narrate even half-formed ideas: "I'm wondering if a heap helps here, since I keep needing the minimum."
- **Get buy-in before coding.** "Does this approach sound good before I write it?"
- **Name your trade-offs.** "O(n) extra space buys me O(n) time."
- **Accept hints gracefully.** A hint isn't a failure. Fold it in out loud: "Ah, so if it's sorted I can use two pointers instead."

---

## Practice drill

Pick any problem from the [worked problems](worked-problems/README.md) you haven't read yet. Set a 30-minute timer. Run the 10 steps **out loud** (record yourself if you can). Then compare against the worked breakdown, layer by layer, and note which layer you skipped or got wrong. That layer is what to study next.

---

Previous: [Layer 6](06-six-parts-of-an-algorithm.md) · Next: [Cheat sheet](cheat-sheet.md) · [Worked problems](worked-problems/README.md)
