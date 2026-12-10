class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        strs=sorted(strs)
        a=strs[0]
        b=strs[-1]
        r=''
        for x in range(min(len(a),len(b))):
            if a[x]==b[x]:
                r+=a[x]
            else:
                break
        return r
        