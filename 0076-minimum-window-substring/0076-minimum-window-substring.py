from collections import Counter

class Solution:
    def minWindow(self, s, t):
        if not t or not s:
            return ""

        need = Counter(t)
        window = {}
        have = 0
        required = len(need)

        l = 0
        ans = ""
        min_len = float('inf')

        for r in range(len(s)):
            char = s[r]
            window[char] = window.get(char, 0) + 1

            if char in need and window[char] == need[char]:
                have += 1

            while have == required:
                if r-l+1 < min_len:
                    min_len = r-l+1
                    ans = s[l:r+1]

                left = s[l]
                window[left] -= 1

                if left in need and window[left] < need[left]:
                    have -= 1

                l += 1

        return ans