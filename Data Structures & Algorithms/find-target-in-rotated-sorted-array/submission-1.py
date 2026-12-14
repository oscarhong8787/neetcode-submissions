class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)-1

        while l<=r:
            m=(l+r)//2
            if nums[m]==target:
                return m
            
            #if mid>=left: left side including mid is in order
            if nums[m]>=nums[l]:
                #if target is not in the left side
                if target>nums[m] or target<nums[l]:
                    l=m+1
                else:
                    r=m-1

            #else: right side including mid is in order
            else:
                #if target is not in the right side
                if target>nums[r] or target<nums[m]:
                    r=m-1
                else:
                    l=m+1
        
        return -1