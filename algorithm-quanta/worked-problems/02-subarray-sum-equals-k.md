# Worked Problem 2: Subarray Sum Equals K

> Given an integer array `nums` and an integer `k`, return the total number of contiguous subarrays whose sum equals `k`.
> Constraints: `1 <= nums.length <= 2 * 10^4`, `-1000 <= nums[i] <= 1000`, `-10^7 <= k <= 10^7`.

---

## Layer 1: Signals

```
INPUT:   int array, unsorted, NEGATIVES ALLOWED (and zeros)
OUTPUT:  a COUNT (not the subarrays themselves)
KEY WORD: "contiguous subarray" + "sum equals k"
n:       up to 2*10^4
```

The **negatives** signal is the most important one here. Keep it in mind.

## Layer 2: Budget

n² = 4·10⁸. That's borderline in C++ and too slow in Python. **Target O(n)**.

## Layer 7, steps 2–3: Examples by hand + brute force

- `[1, 1, 1], k = 2` → `[1,1]` at positions 0–1 and 1–2 → **2**
- `[1, -1, 0], k = 0` → `[1,-1]`, `[0]`, `[1,-1,0]` → **3**
- `[0, 0, 0], k = 0` → every one of the 6 subarrays → **6**

Brute force: fix a start `i`, extend `j` while keeping a running total. O(n²).

```python
for i in range(n):
    total = 0
    for j in range(i, n):
        total += nums[j]
        if total == k: count += 1
```

## The tempting wrong turn: sliding window

"Contiguous + sum" looks like a sliding window. But a window only works when **growing it moves the sum in one direction**. With negatives, adding an element can **decrease** the sum, so "shrink when the sum is too big" no longer guarantees anything. `[1, -1, 0], k = 0` breaks it.

> This is exactly why [Layer 1](../01-reading-signals.md#quantum-12-input-properties) has you write down "negatives?". That one signal rules out the most obvious pattern.

## Layer 4: Repeated work

The brute force asks, for every end `j`: *"how many starts `i` give `sum(i..j) == k`?"*, and it answers by scanning all the `i`s again.

Rewrite the sum using prefix sums (`P[t]` = sum of the first `t` elements):

```
sum(i..j) = P[j+1] - P[i] == k   <=>   P[i] == P[j+1] - k
```

So the question becomes: **"How many earlier prefix sums equal `current_prefix - k`?"** That's a lookup by value, and it's being answered with a loop. That's the repeated work.

## Layer 3: Operations → data structure

The repeated operation is *"how many times have I seen the value X?"*, which is a frequency lookup by key → a **hash map `prefix_sum → count`**.

## Layer 5: Pattern

"Subarray sum = k" with negatives → **prefix sum + hash map** (the complement-lookup family, like Two Sum).

## Layer 6: Six parts

| Part | Answer |
|------|--------|
| **State** | `prefix` (running sum), `seen = {prefix value: count}`, `count` |
| **Order** | Left to right over `nums` |
| **Transition** | `prefix += x`; `count += seen[prefix - k]`; `seen[prefix] += 1` |
| **Invariant** | Before processing index j, `seen` holds the counts of all prefix sums `P[0..j]`, i.e. every possible start `i ≤ j` |
| **Stop / base** | Base: `seen = {0: 1}`, the empty prefix. This allows subarrays that start at index 0 |
| **Answer** | `count` after the loop |

**Why `{0: 1}`?** If `nums[0..j]` itself sums to k, then `prefix - k == 0`, and you need the empty prefix to be counted once.

**Why look up *before* inserting?** Otherwise, when `k == 0`, the current prefix would match itself and count an empty subarray.

## Layer 7, steps 8–10: Code, trace, analyze

```python
def subarray_sum(nums: list[int], k: int) -> int:
    seen = {0: 1}  # prefix sum -> how many times seen; empty prefix counts once
    prefix = 0
    count = 0
    for x in nums:
        prefix += x
        count += seen.get(prefix - k, 0)
        seen[prefix] = seen.get(prefix, 0) + 1
    return count
```

**Trace `[1, -1, 0], k = 0`:**

| x | prefix | look up `prefix-k` | found | count | seen after |
|---|--------|--------------------|-------|-------|------------|
| — | 0 | — | — | 0 | {0:1} |
| 1 | 1 | 1 | 0 | 0 | {0:1, 1:1} |
| -1 | 0 | 0 | 1 | 1 | {0:2, 1:1} |
| 0 | 0 | 0 | 2 | 3 | {0:3, 1:1} |

**Complexity:** O(n) time, O(n) space.

**Follow-up you might be asked:** "What if all numbers are positive?" → Then a sliding window works with O(1) space. Say this out loud. It shows you understand *why* the pattern applies.

---

## Quanta takeaways

- **Negatives → no window on sums.** Switch to prefix sums.
- `sum(i..j) = P[j+1] - P[i]` turns a **range question** into a **lookup question**.
- Complement lookup (`target - x`, `prefix - k`) + a hash map is one of the most reused quanta in interviews.
- Seed the map with the "empty" case (`{0: 1}`), and look up before you insert.

← [Longest Substring](01-longest-substring-without-repeating.md) · Next: [Course Schedule](03-course-schedule.md)
