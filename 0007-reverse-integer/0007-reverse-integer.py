class Solution:
    def reverse(self, x: int) -> int:

        ans = 0
        sign = -1 if x < 0 else 1
        x = abs(x)

        while x > 0:
            digit = x % 10

            if ans > (2**31 - 1 - digit) // 10:
                return 0

            ans = ans * 10 + digit
            x //= 10

        return ans * sign
