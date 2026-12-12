class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mapp = defaultdict(list)
        for word in strs:
            count = [0]*26
            for i in word:
                count[ord(i)-ord("a")]+=1
            mapp[tuple(count)].append(word)
        return list(mapp.values())