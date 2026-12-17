class Solution:
    def minWindow(self, s: str, t: str) -> str:
        S= len(s)
        T = len(t)
        if S<T:
            return ''
        # t charachters frequency dictionary table
        t_chars = {}
        for ch in t:
            if ch not in t_chars:
                t_chars[ch] = 1
            else:
                t_chars[ch] += 1
        min_win = float("inf")
        start_idx =-1
        window_chars = {}

        l = 0

        def valid():
            for key in t_chars:
                if key not in window_chars:
                    return False
                elif window_chars[key] < t_chars[key]:
                    return False
            return True

        for r in range(S):
            if s[r] not in window_chars:
                window_chars[s[r]] = 1
            else:
                window_chars[s[r]] += 1

            while valid():
                w = r-l+1
                if w < min_win:
                    start_idx = l
                    min_win = w
                if window_chars[s[l]]==1:
                    del window_chars[s[l]]
                else:
                    window_chars[s[l]]-=1
                l+=1

        if min_win == float("inf"):
            return ''
        else:
            return s[start_idx:start_idx+min_win]
        # time complexity O(n*52) because of ABC... and abc...
        # space complexity O(52)