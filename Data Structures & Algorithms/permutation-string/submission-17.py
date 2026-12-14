class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        dic1=Counter(s1)
        l,r=0,len(s1)-1
        dic2=Counter(s2[l:r+1])
        while r<len(s2):
            if r!=len(s1)-1:
                dic2[s2[r]] = dic2.get(s2[r], 0) + 1
                dic2[s2[l-1]]= dic2[s2[l-1]]-1
                if dic2[s2[l-1]]<=0:
                    del dic2[s2[l-1]]
                
                
            print(dic2)
            if dic1==dic2:
                return True
            r+=1
            l+=1
        return False
    


