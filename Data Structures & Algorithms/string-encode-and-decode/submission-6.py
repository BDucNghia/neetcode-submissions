class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        res = []
        for i in strs:
            res.append(str(len(i)))
            res.append(",")
        res.append("#")
        res.extend(strs)
        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        size, res = [], []
        index = s.find("#")
        sizes = s[0:index-1]
        size = sizes.split(",")
        string = s[index+1:]
        print(size)
        print(string)
        i = 0
        for sz in size:
            end = i + int(sz)
            res.append(string[i:end])
            i = end
        return res
