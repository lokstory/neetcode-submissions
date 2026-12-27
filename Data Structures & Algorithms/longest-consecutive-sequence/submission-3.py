class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        nums.sort()
        result: int = 1
        current: int = 1
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                continue
            
            if nums[i] == nums[i - 1] + 1:
                current = current + 1
            
                if current > result:
                    result = current
            else:
                current = 1
        
        return result

        