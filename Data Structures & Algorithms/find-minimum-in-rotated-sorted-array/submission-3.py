class Solution:
    def findMin(self, nums: List[int]) -> int:
        #if mid<most right, min must be in left including mid
        #otherwise it must be in right including mid
        l, r = 0, len(nums)-1
        while l<r:
            m=(l+r)//2
            if nums[m]<nums[r]: r=m
            elif nums[m]>=nums[r]: l=m+1
            else: return nums[m]
        return nums[l]