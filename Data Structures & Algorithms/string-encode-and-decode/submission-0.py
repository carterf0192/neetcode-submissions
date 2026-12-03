class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for i in strs:
            encoded_string += str(len(i))+ "#" + i
        return encoded_string

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0 
        while i < len(s):
            j = s.index("#", i)
            length = int(s[i:j])

            start = j + 1
            end = start + length 
            res.append(s[start:end])
            i = end
        return list(res)
