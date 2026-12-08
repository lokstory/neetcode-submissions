class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        x = "".join(sorted(s))
        y = "".join(sorted(t))

        for i in range(len(x)):
            if x[i] != y[i]:
                return False
        
        return True
