class Solution:
    def encode(self, strs: List[str]) -> str:
        res: str = ""

        for item in strs:
            length = len(item)
            res += f"{length}#{item}"
        return res

    def decode(self, s: str) -> List[str]:
        res, i = [], 0
    
        while i < len(s):
            delimiter = s.find("#", i)
            length_of_item = int(s[i:delimiter])
            start_index = delimiter + 1
            end_index = start_index + length_of_item
            content = s[start_index:end_index]
            res.append(content)
            i = end_index
        return res
