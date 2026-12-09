class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ret: list[list[str]] = []
        str_list_dict: dict[str, list[str]] = {}

        for s in strs:
            sorted_s = "".join(sorted(s))

            if sorted_s not in str_list_dict:
                l = []
                ret.append(l)
                str_list_dict[sorted_s] = l
            
            str_list_dict[sorted_s].append(s)

        return ret
        