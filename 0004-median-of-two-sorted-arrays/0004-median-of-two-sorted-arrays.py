class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2

        if len(A) > len(B):
            A, B = B, A

        m, n = len(A), len(B)
        l, r = 0, m

        while l <= r:
            i = (l + r) // 2
            j = (m + n + 1) // 2 - i

            leftA = A[i-1] if i > 0 else float('-inf')
            rightA = A[i] if i < m else float('inf')

            leftB = B[j-1] if j > 0 else float('-inf')
            rightB = B[j] if j < n else float('inf')

            if leftA <= rightB and leftB <= rightA:
                if (m+n) % 2:
                    return max(leftA, leftB)

                return (max(leftA, leftB) + min(rightA, rightB)) / 2

            elif leftA > rightB:
                r = i - 1
            else:
                l = i + 1
        # nums = nums1 + nums2
        # nums.sort()
        # n = len(nums)

        # if n % 2 == 0:
        #     return (nums[n//2] + nums[n//2-1]) / 2
        # else:
        #     return nums[n//2]