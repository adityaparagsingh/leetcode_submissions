class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t):
            return False
        elif s in t:
            return True
        else:
            j = 0
            k = 0

            for ch in t:
                old_j, old_k = j, k

                if old_j < len(s) and s[old_j] == ch:
                    j = old_j + 1

                if old_k < len(s) and s[old_k] == ch:
                    k = old_k + 1
                elif old_j < len(s):
                    k = max(k, old_j + 1)

            return j == len(s) or k == len(s)