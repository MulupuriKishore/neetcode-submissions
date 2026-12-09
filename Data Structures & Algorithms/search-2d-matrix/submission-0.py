class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ro = len(matrix)
        co = len(matrix[0])
        t = 0
        b = ro-1
        while t<=b:
            m = (t+b) // 2
            if target > matrix[m][-1]:
                t = m +1
            elif target < matrix[m][0]:
                b = m-1
            else:
                break
        if not t <= b:
            return False
        m = (t+b)//2
        l = 0
        r = co-1
        while l <= r:
            m1 = (l+r)//2
            if target > matrix[m][m1]:
                l=m1+1
            elif target < matrix[m][m1]:
                r=m1-1
            else:
                return True
        return False

        