class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maximum=0
        l, r = 0, len(heights)-1
        while l<r:
            v = (r-l)*min(heights[l], heights[r])
            if v>maximum: maximum=v
            else:
                if heights[l]>heights[r]:
                    r-=1
                else:
                    l+=1
        return maximum