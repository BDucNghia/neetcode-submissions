class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for s in strs:
            count = {}

            for i in s:
                count[i] = count.get(i,0) + 1;
            
            key = tuple(sorted(count.items()))

            d.setdefault(key,[]).append(s)
        return list(d.values())

                