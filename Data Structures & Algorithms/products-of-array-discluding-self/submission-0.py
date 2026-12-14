class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, suffix, result = [], [], []
        for i in range(len(nums)):
            if i==0: prefix.append(1)
            else: prefix.append(nums[i-1]*prefix[i-1])
        
        for i in range(len(nums)):
            if i==0: suffix.append(1)
            else: suffix.append(nums[len(nums)-i]*suffix[i-1])
        
        for i in range(len(nums)):
            result.append(prefix[i]*suffix[len(nums)-i-1])
        
        return result