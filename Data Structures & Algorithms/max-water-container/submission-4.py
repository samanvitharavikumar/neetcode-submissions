class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        #Each number represents the height of a vertical bar.
        #width*height is the area
        #width=r-l
        #height=min(heights of l,r)

        l=0
        r=len(heights)-1
        maxarea=0
        while l<r:
            width=r-l
            height=min(heights[r],heights[l])
            area=width*height
            maxarea=max(maxarea,area)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return maxarea