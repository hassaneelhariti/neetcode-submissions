class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s)<=3:
            return len(set(s))
        if len(set(s))==len(s):
            return len(s)
        l=0
        res=0
        dicset=set()
        for r in range(len(s)):
            while s[r]  in dicset:
                dicset.remove(s[l])
                l+=1
            dicset.add(s[r])
            res=max(res,r-l+1)
        return res

                 