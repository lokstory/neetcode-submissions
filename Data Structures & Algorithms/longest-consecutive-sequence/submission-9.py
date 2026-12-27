class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        d = defaultdict(int)
        result: int = 0

        for n in nums:
            if d[n]:
                continue
            
            d[n] = d[n - 1] + d[n + 1] + 1
            d[n - d[n - 1]] = d[n]
            d[n + d[n + 1]] = d[n]
            result = max(result, d[n])
            
        return result

        