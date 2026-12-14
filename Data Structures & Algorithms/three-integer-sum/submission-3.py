class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #sort, then choose the most left unchecked one
        nums.sort()
        result = []
        #check if it's the same as its left
        for i in range(len(nums)):
            if i !=0 and nums[i] == nums[i-1]:
                continue
            #use two pointers among its right elements to find the correct pair
            l,r=i+1,len(nums)-1
            while l<r:
                if nums[i]+nums[l]+nums[r] == 0:
                    result.append([nums[i], nums[l], nums[r]])
                    l+=1
                    r-=1
                    while nums[l]==nums[l-1] and l<r: l+=1
                    while nums[r]==nums[r+1] and l<r: r-=1
                elif nums[i]+nums[l]+nums[r] > 0:
                    r-=1
                else:
                    l+=1
            #if no legit pair then continue
        return result