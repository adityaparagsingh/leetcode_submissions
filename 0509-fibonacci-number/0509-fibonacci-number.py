class Solution:
    def fib(self, n: int) -> int:
        # if n==1 or n == 2:
        #     return 1
        # elif (n == 0):
        #     return 0
        # else:
        #     return self.fib(n-1) + self.fib(n-2)

        memo = {0:0,1:1}

        def f(x):
            if x in memo:
                return memo[x]
            else:
                memo[x] = f(x-1) + f(x-2)
                return memo[x]
        return f(n)