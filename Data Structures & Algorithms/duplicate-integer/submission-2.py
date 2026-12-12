class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num = {}
        for n in nums:
            if n not in num:
                num[n] = 1
            else:
                return True
        return False