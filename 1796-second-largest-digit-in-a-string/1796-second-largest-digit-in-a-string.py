class Solution:
    def secondHighest(self, s: str) -> int:
        res = []

        for c in s:
            if c.isdigit() and int(c) not in res:
                res.append(int(c))

        res.sort()

        if len(res) >= 2:
            return res[-2]

        return -1
