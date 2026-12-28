class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        reach = -1

        for i in range(n):
            if lights[i] > 0:
                reach = max(reach, i + lights[i])
            elif i <= reach:
                lights[i] = -1

        left, gap, ans = n, 0, 0

        for i in range(n - 1, -1, -1):
            if lights[i] > 0:
                left = min(left, i - lights[i])

            if lights[i] == 0 and i < left:
                gap += 1
            else:
                ans += (gap + 2) // 3
                gap = 0

        return ans + (gap + 2) // 3