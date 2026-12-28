# Worked Problem 1: Longest Substring Without Repeating Characters

> Given a string `s`, return the length of the longest substring without repeating characters.
> Constraints: `0 <= s.length <= 5 * 10^4`; `s` is English letters, digits, symbols, and spaces.

---

## Layer 1: Signals

```
INPUT:   string, unsorted, duplicates obviously present, alphabet <= ~128 (ASCII)
OUTPUT:  single number (a length)
KEY WORD: "substring" => CONTIGUOUS. "longest" => optimize over windows
n:       up to 5*10^4
```

## Layer 2: Budget

n = 5·10⁴, so n² = 2.5·10⁹ is too slow. **Target O(n)** (or O(n log n)).

## Layer 7, steps 2–3: Examples by hand + brute force

- `"abcabcbb"` → `"abc"` → **3**
- `"abba"` → `"ab"` or `"ba"` → **2** (a tricky case: the left boundary must never move backwards)
- `""` → **0**

Brute force: for each start `i`, extend `j` until you hit a repeat, keeping a `set`. That's O(n²) in the worst case (and O(n³) if you re-check each substring from scratch).

```python
for i in range(n):
    seen = set()
    for j in range(i, n):
        if s[j] in seen: break
        seen.add(s[j]); best = max(best, j - i + 1)
```

## Layer 4: Repeated work

When the duplicate shows up at `j`, the brute force **throws the whole window away** and restarts at `i + 1`. But `s[i+1..j-1]` was already known to be repeat-free. It re-checks substrings it already validated.

→ **Fix:** don't restart. **Slide** the left edge forward just past the earlier copy of the duplicate. This is the sliding-window row of the table.

## Layer 3: Operations → data structure

The repeated operation is *"have I seen this character inside the current window, and where?"* That's membership **plus** a position, so a **hash map `char → last index`**. (A set also works if you shrink the window one character at a time. The map lets you jump `left` directly.)

## Layer 5: Pattern

Contiguous + longest + a validity condition ("no repeats") → **sliding window (variable size)**.

## Layer 6: Six parts

| Part | Answer |
|------|--------|
| **State** | `left`, `last = {char: last index}`, `best` |
| **Order** | `right` from 0 to n−1 |
| **Transition** | If `ch` was last seen at an index ≥ `left`, set `left = last[ch] + 1`. Then `last[ch] = right` |
| **Invariant** | `s[left..right]` contains no repeated character |
| **Stop / base** | The loop ends at the end of the string; an empty string returns 0 |
| **Answer** | `best = max(best, right - left + 1)` after each step |

**Why the `last[ch] >= left` check matters:** in `"abba"`, at the final `a`, `last['a'] = 0`, but `left` is already 2. Without the check, `left` would jump *back* to 1 and break the invariant.

## Layer 7, steps 8–10: Code, trace, analyze

```python
def length_of_longest_substring(s: str) -> int:
    last = {}      # char -> last index where it appeared
    left = 0       # window is s[left..right]
    best = 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1          # jump past the previous copy
        last[ch] = right
        best = max(best, right - left + 1)
    return best
```

**Trace `"abba"`:**

| right | ch | last before | left | window | best |
|-------|----|-------------|------|--------|------|
| 0 | a | {} | 0 | a | 1 |
| 1 | b | {a:0} | 0 | ab | 2 |
| 2 | b | {a:0,b:1} | **2** | b | 2 |
| 3 | a | {a:0,b:2} | 2 (0 < 2, so no move) | ba | 2 |

**Complexity:** O(n) time (one pass, O(1) per step). O(min(n, alphabet)) space for the map.

---

## Quanta takeaways

- "Substring/subarray" + "longest/shortest" → think **window** first.
- A window needs a **validity invariant**. The data structure exists to check that invariant in O(1).
- `left` only moves forward. That's why the total is O(n).

← [Worked problems](README.md) · Next: [Subarray Sum Equals K](02-subarray-sum-equals-k.md)
