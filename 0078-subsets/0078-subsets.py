class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        res = []
        sol = []

        def backtrack(i):
            if i == n:
                res.append(sol[:])
                return 
            #dont pick nums[i] 
            backtrack(i+1)
            
            #dont pick nums[i]
            sol.append(nums[i])
            backtrack(i+1)
            sol.pop()

        backtrack(0)
        return res