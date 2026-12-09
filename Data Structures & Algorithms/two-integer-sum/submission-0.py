class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_id_dict: dict[int, int] = {}

        for i, n in enumerate(nums):
            diff: int = target - n
            
            if diff in num_id_dict:
                return [num_id_dict.get(diff), i]
            
            num_id_dict[n] = i

        return []
        