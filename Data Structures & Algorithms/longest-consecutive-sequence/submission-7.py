class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        my_set = set(nums)
        longest = 0 

        for num in my_set :
            if (num - 1) in my_set : continue 

            length = 1
            while (num + length) in my_set :
                length += 1
            longest = max(length , longest)
        return longest
        