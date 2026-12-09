class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        r = defaultdict(list)
        for x in strs:
            sx = ''.join(sorted(x))
            r[sx].append(x)
        return list(r.values())
        