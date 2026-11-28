class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        # n = len(nums)
        # res = []
        # arr = list(range(1, n+1))
        # nums.sort()
        # for num in arr:
        #     if num not in nums:
        #         res.append(num)

        # return res
        n = len(nums)
        a = []
        b = set(nums)

        for i in range(1, n + 1):
            if i not in b:
                a.append(i)

        return a