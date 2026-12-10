class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        ret = []

        while (delimiter_id := s.find("#")) != -1:
            prefix = s[:delimiter_id]
            length = int(prefix)
            suffix = s[delimiter_id + 1:delimiter_id + 1 + length]
            print(prefix)
            print(suffix)
            ret.append(suffix)

            s = s[delimiter_id + 1 + length:]

        return ret
