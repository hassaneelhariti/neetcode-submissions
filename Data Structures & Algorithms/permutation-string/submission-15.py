class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        dic1=Counter(s1)
        l,r=0,len(s1)
        while r<=len(s2):
            dic2=Counter(s2[l:r])
            print(dic2)
            if dic1==dic2:
                return True
            r+=1
            l+=1
        return False
    


