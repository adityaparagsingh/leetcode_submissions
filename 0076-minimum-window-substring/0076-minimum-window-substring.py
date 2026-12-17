# class Solution:
#     def minWindow(self, s: str, t: str) -> str:
#         S= len(s)
#         T = len(t)
#         if S<T:
#             return ''
#         # t charachters frequency dictionary table
#         t_chars = {}
#         for ch in t:
#             if ch not in t_chars:
#                 t_chars[ch] = 1
#             else:
#                 t_chars[ch] += 1
#         min_win = float("inf")
#         start_idx =-1
#         window_chars = {}

#         l = 0

#         def valid():
#             for key in t_chars:
#                 if key not in window_chars:
#                     return False
#                 elif window_chars[key] < t_chars[key]:
#                     return False
#             return True

#         for r in range(S):
#             if s[r] not in window_chars:
#                 window_chars[s[r]] = 1
#             else:
#                 window_chars[s[r]] += 1

#             while valid():
#                 w = r-l+1
#                 if w < min_win:
#                     start_idx = l
#                     min_win = w
#                 if window_chars[s[l]]==1:
#                     del window_chars[s[l]]
#                 else:
#                     window_chars[s[l]]-=1
#                 l+=1

#         if min_win == float("inf"):
#             return ''
#         else:
#             return s[start_idx:start_idx+min_win]
#         # time complexity O(n*52) because of ABC... and abc...
#         # space complexity O(52)
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ''

        t_chars = {}
        for ch in t:
            t_chars[ch] = t_chars.get(ch, 0) + 1

        window_chars = {}
        required = len(t_chars)
        formed = 0

        min_win = float('inf')
        start_idx = -1
        l = 0

        for r in range(len(s)):
            ch = s[r]
            window_chars[ch] = window_chars.get(ch, 0) + 1

            if ch in t_chars and window_chars[ch] == t_chars[ch]:
                formed += 1

            while formed == required:
                w = r - l + 1

                if w < min_win:
                    min_win = w
                    start_idx = l

                left = s[l]

                if left in t_chars and window_chars[left] == t_chars[left]:
                    formed -= 1

                window_chars[left] -= 1
                l += 1

        if start_idx == -1:
            return ''

        return s[start_idx:start_idx + min_win]