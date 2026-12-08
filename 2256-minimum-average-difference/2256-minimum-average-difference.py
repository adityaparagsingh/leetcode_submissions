class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left = 0
        ans = float('inf')
        index = 0

        for i in range(n):
            left += nums[i]
            right = total - left

            lavg = left // (i + 1)
            ravg = right // (n - i - 1) if i < n - 1 else 0

            diff = abs(lavg - ravg)

            if diff < ans:
                ans = diff
                index = i

        return index
        # res = []
        # n = len(nums)

        # for i in range(n):
        #     lavg = sum(nums[:i+1]) // (i+1)
        #     ravg = sum(nums[i+1:]) // (n-i-1) if i < n-1 else 0

        #     res.append(abs(lavg-ravg))

        # return res.index(min(res))