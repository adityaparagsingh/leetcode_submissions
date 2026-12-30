from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        c = Counter(arr)
        res = []
        for ch in arr:
            if c[ch]==1:
                res.append(ch)
        return res[k-1] if len(res)>=k else ""