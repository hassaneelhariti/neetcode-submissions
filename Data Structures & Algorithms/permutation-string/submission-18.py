class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)
        if n > len(s2):
            return False
        dic1=Counter(s1)
        l,r=0,n-1
        dic2=Counter(s2[l:n])
        if dic1 == dic2:
            return True
        while r<len(s2):
            if r!=n-1:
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
    


