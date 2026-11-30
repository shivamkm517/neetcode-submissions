class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        leaders = []
        maxi = 0

        for i in range(len(heights)-1, -1, -1):
            if heights[i] > maxi:
                maxi = heights[i]

                leaders.append(i)
        
        return leaders[::-1]