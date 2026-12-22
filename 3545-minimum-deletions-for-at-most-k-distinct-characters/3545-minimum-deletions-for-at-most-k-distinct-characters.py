from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)

        arr = sorted(freq.values())
        ans = 0

        while len(arr) > k:
            ans += arr.pop(0)

        return ans
        