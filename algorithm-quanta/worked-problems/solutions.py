"""Runnable solutions for the worked problems. Run: python solutions.py"""
from collections import deque


# --- 1. Longest Substring Without Repeating Characters --------------------

def length_of_longest_substring_brute(s: str) -> int:
    best = 0
    for i in range(len(s)):
        seen = set()
        for j in range(i, len(s)):
            if s[j] in seen:
                break
            seen.add(s[j])
            best = max(best, j - i + 1)
    return best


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


# --- 2. Subarray Sum Equals K ---------------------------------------------

def subarray_sum_brute(nums: list[int], k: int) -> int:
    count = 0
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            if total == k:
                count += 1
    return count


def subarray_sum(nums: list[int], k: int) -> int:
    seen = {0: 1}  # prefix sum -> how many times seen; empty prefix counts once
    prefix = 0
    count = 0
    for x in nums:
        prefix += x
        count += seen.get(prefix - k, 0)
        seen[prefix] = seen.get(prefix, 0) + 1
    return count


# --- 3. Course Schedule (I and II) ----------------------------------------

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


# --- tests -----------------------------------------------------------------

def _check_order(n, prereqs, order):
    pos = {c: i for i, c in enumerate(order)}
    return len(order) == n and all(pos[p] < pos[c] for c, p in prereqs)


if __name__ == "__main__":
    import random

    for s, want in [("abcabcbb", 3), ("bbbbb", 1), ("pwwkew", 3), ("", 0),
                    ("a", 1), ("abba", 2), ("dvdf", 3), (" ", 1)]:
        assert length_of_longest_substring(s) == want, (s, want)
    for _ in range(500):
        s = "".join(random.choice("abcd") for _ in range(random.randint(0, 12)))
        assert length_of_longest_substring(s) == length_of_longest_substring_brute(s), s

    for nums, k, want in [([1, 1, 1], 2, 2), ([1, 2, 3], 3, 2), ([1, -1, 0], 0, 3),
                          ([], 0, 0), ([3], 3, 1), ([0, 0, 0], 0, 6)]:
        assert subarray_sum(nums, k) == want, (nums, k, want)
    for _ in range(500):
        nums = [random.randint(-3, 3) for _ in range(random.randint(0, 12))]
        k = random.randint(-4, 4)
        assert subarray_sum(nums, k) == subarray_sum_brute(nums, k), (nums, k)

    assert can_finish(2, [[1, 0]]) is True
    assert can_finish(2, [[1, 0], [0, 1]]) is False
    assert can_finish(1, []) is True
    assert can_finish(3, [[0, 1], [1, 2], [2, 0]]) is False
    p = [[1, 0], [2, 0], [3, 1], [3, 2]]
    assert _check_order(4, p, find_order(4, p))
    assert find_order(3, [[1, 1]]) == []   # self-loop is a cycle

    print("All worked-problem tests passed.")
