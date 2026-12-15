class Solution:
    def mySqrt(self, x: int) -> int:
        l = 0
        r = x
        while r>=l:
            m = (l+r)//2
            if m * m == x:
                return m
            elif m * m > x:
                r = m-1
            else:
                l = m+1
        return r
#newtons method sol
# class Solution:
#     def mySqrt(self, x: int) -> int:
#         if x == 0:
#             return 0

#         guess = x

#         while guess * guess > x:
#             guess = (guess + x / guess) / 2

#         return int(guess)