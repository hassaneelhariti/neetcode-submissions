class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res=0
        l,r=0,1
        dic={s[l]:1}
        resf=0
        if len(s)==1: return 1
        while r<len(s):
            dic[s[r]]=dic.get(s[r],0)+1
            while r-l+1-max(dic.values())>k:
                dic[s[l]]-=1
                l+=1

            
              
            resf=max(resf,r-l+1)
            r+=1
            
            
            
            
            
        return resf
            
