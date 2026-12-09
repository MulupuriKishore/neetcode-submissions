class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums)==0:
            return [[]]
        perms = self.permute(nums[1:])
        r=[]
        for p in perms:
            for x in range(len(p)+1):
                pc = p.copy()
                pc.insert(x,nums[0])
                r.append(pc)
        return r