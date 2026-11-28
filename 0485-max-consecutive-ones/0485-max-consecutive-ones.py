class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        maxcount, ans = 0 , 0
        for num in nums:
            if num == 1:
                maxcount += 1
            else:
                ans = max(ans, maxcount)
                maxcount = 0

        return max(ans, maxcount)