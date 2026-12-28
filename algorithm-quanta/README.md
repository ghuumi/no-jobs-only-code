# Algorithm Quanta: How to Pick the Algorithm, Data Structure, and Methods

Interview problems feel hard when you treat each one as a new puzzle. They get easier once you see that every solution is built from a small set of **quanta**: tiny, repeatable decisions you can make one at a time.

This guide splits "build a solution" into **7 layers**. Each layer takes in what the previous one produced and answers one narrow question.

```mermaid
flowchart TD
    A[1. Read signals] --> B[2. n to target complexity]
    B --> C[3. Operations to data structure]
    C --> D[4. Remove repeated work]
    D --> E[5. Clues to pattern]
    E --> F[6. Six parts of the algorithm]
    F --> G[7. Interview loop: code, trace, analyze]
```

| # | Layer | The one question it answers | Output |
|---|-------|-----------------------------|--------|
| 1 | [Reading signals](01-reading-signals.md) | What exactly am I given and what must I return? | Input shape, properties, output shape, n |
| 2 | [n → target complexity](02-n-to-complexity.md) | How fast must my solution be? | A complexity budget, e.g. O(n log n) |
| 3 | [Operations → data structure](03-operations-to-data-structures.md) | Which operations do I repeat, and what makes them cheap? | Data structure(s) |
| 4 | [Optimization = remove repeated work](04-optimization-repeated-work.md) | What does brute force recompute? | The trick that removes it |
| 5 | [Problem clues → pattern](05-clues-to-patterns.md) | Which known template fits? | A named pattern + skeleton |
| 6 | [Six parts of any algorithm](06-six-parts-of-an-algorithm.md) | What exactly does my loop/recursion do? | State, order, transition, invariant, stop, answer |
| 7 | [Interview loop](07-interview-loop.md) | How do I run all of this live? | A repeatable 10-step script |

Also included:

- [Cheat sheet](cheat-sheet.md): every layer on one page, for review right before an interview.
- [Worked problems](worked-problems/README.md): three problems taken through every layer, each with working Python.

## How to study this

1. **Read one layer a day.** Do its drills *before* you expand the answers.
2. **Do the worked problems by hand.** Cover the solution and try to fill in each layer yourself.
3. **On every new LeetCode problem, write the layers down before you code**, even when the answer seems obvious. You're training the decision process, not memorizing solutions.
4. **When you get stuck, find the layer you skipped.** Nearly every "I didn't know which algorithm" moment comes from skipping layer 1 (a missed signal) or layer 4 (repeated work you never named).

## The whole idea in 4 lines

> **Signals** set the **budget** (n).
> The **operations** you repeat choose the **data structure**.
> The **repeated work** in brute force points to the **optimization**.
> The **clues** name the **pattern**, and the **six parts** turn the pattern into code.

All code is Python 3. The worked-problem solutions are runnable: `python algorithm-quanta/worked-problems/solutions.py`.
