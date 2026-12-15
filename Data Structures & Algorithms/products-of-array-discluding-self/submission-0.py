class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixes: list[int] = []
        suffixes: list[int] = []
        current: int = 1

        for i, num in enumerate(nums):
            prefixes.append(current)
            current = current * num

        current = 1

        for i in range(len(nums) - 1, -1, -1):
            suffixes.append(current)
            current = current * nums[i]

        ret: list[int] = []

        for i in range(len(nums)):
            ret.append(prefixes[i] * suffixes[len(nums) - 1 - i])

        return ret 

        