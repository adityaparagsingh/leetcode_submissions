class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        l =0 
        minlen=float('inf')
        win = 0
        for r in range(len(nums)):
            win += nums[r]
            while win >=target:
                minlen = min(minlen, r-l+1)
                win-=nums[l]
                l+=1
        return 0 if minlen == float('inf') else minlen