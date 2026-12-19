class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        dic1=Counter(s1)
        l,r=0,len(s1)-1
        dic2=Counter(s2[l:r+1])
        while r<len(s2):
            print(dic1)
            print(dic2)
            if l>0:
                if dic2[s2[l-1]]==1:
                    del dic2[s2[l-1]]
                else:
                    dic2[s2[l-1]]-=1
                if dic2[s2[r]]:
                    dic2[s2[r]]+=1
                else:
                    dic2[s2[r]]=1
            if dic1==dic2:
                return True
            l+=1
            r+=1
            
        return False
