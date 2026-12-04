class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        # l = 0 
        # r = n - 1
        # while l<=r:
        #     if s[l]==s[r]:
        #         return l
        #     else:
        #         l+=1
        #         r-=1
        # return -1

        for i in range((n+1)//2):
            if s[i] == s[n - i - 1]:
                return i
        return -1