class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_dict: dict[int, int] = {}
        
        for n in nums:
            count_dict[n] = count_dict.get(n, 0) + 1

        sorted_keys: list[int] = sorted(count_dict, key=count_dict.get, reverse=True)
        
        return sorted_keys[:k]
            

        