class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        zero_count = 0

        for num in nums:
            if num == 0:
                zero_count += 1

        res = math.prod(nums)
        ans = []

        if zero_count > 1:
            return [0] * len(nums)

        if zero_count == 1:
            for num in nums:
                if num == 0:
                    ans.append(math.prod([n for n in nums if n != 0]))
                else:
                    ans.append(0)
            return ans

        for num in nums:
            ans.append(res // num)

        return ans