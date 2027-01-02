class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if len(nums) ==  1 :return 1
        
        myset = set(nums)
        longest = 0 

        for num in myset :
            
            if (num - 1) not in myset:
                length = 1  
                while (num + length ) in myset :
                    length +=1 
                longest = max (length , longest )
        return longest