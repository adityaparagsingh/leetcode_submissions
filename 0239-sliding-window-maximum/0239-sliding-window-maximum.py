
from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        result = []
        dq = deque()

        for i in range(len(nums)):

            # Remove indices outside the current window
            if dq and dq[0] <= i - k:
                dq.popleft()

            # Maintain decreasing order
            while dq and nums[dq[-1]] < nums[i]:
                dq.pop()

            # Insert current index
            dq.append(i)

            # Store maximum of the current window
            if i >= k - 1:
                result.append(nums[dq[0]])

        return result
        # l = 0 
        # arr = []
        # for r in range(len(nums)):
        #     if r-l+1 == k:
        #         arr.append(max(nums[l:r+1]))
        #         l+=1
        # return arr