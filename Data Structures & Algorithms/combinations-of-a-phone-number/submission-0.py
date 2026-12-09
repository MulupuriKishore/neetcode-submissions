class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        r=[]
        d = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }
        def bt(x,c):
            if len(c) == len(digits):
                r.append(c)
                return 
            for i in d[digits[x]]:
                bt(x+1,c+i)
        bt(0,'')
        return r