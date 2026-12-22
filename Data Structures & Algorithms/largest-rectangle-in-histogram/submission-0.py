class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        ma=0
        st=[]
        for x,h in enumerate(heights):
            s=x
            while st and st[-1][1]>h:
                i,he=st.pop()
                ma=max(ma,he*(x-i))
                s=i
            st.append((s,h))
        for x,h in st:
            ma=max(ma,h*(len(heights)-x))
        return ma
        