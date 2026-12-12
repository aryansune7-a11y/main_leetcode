class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()

        a = 0
        b = 0

        for x in nums:
            x = abs(x)

            if x >= a:
                b = a
                a = x
            elif x > b:
                b = x

        ans = a * b * (10**5)

        if len(nums) >= 4:
            x = nums[-1] * nums[-2] * nums[-3]
            y = nums[0] * nums[1] * nums[-1]

            ans = max(ans, x, y)

        return ans