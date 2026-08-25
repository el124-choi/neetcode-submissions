class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        e = {};
        for i in range(0, len(nums)): 
            e[nums[i]] = 0;
        if len(e) != len(nums):
            return True
        else: 
            return False 
        
        