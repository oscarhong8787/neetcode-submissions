class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charset = set(s)
        res=0
        for word in charset:
            count=l=0
            for r in range(len(s)):
                if s[r]==word:
                    count+=1
                while r-l+1-count>k:
                    if s[l]==word:
                        count-=1
                    l+=1
                res = max(res, r-l+1)
        return res