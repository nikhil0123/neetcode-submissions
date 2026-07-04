class Solution:
    def trap(self, height: List[int]) -> int:
        i=0
        j=len(height)-1
        area=0
        left=0
        right=0
        while(i<j):
            if height[i]<height[j]:
                if height[i]>left:
                    left=height[i]
                else:
                    area+=left-height[i]
                    i+=1
            else:
                if height[j]>right:
                    right=height[j]
                else:
                    area+=right-height[j]
                j-=1
        return area
                



        
        
