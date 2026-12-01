from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x, y):
            return x * y // gcd(x, y)

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        l, r = 1, n * min(a, b, c)

        while l < r:
            mid = (l + r) // 2

            count = (mid // a + mid // b + mid // c
                     - mid // ab - mid // bc - mid // ac
                     + mid // abc)

            if count >= n:
                r = mid
            else:
                l = mid + 1

        return l

        # arr = []

        # i = 1
        # while len(arr) < n:
        #     if i % a == 0 or i % b == 0 or i % c == 0:
        #         arr.append(i)
        #     i += 1

        # return arr[n-1]