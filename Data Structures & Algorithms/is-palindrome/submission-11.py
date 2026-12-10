class Solution:
    def isPalindrome(self, s: str) -> bool:
        res=""
        for i in s:
            if i.isalnum():
                res+=i
        s=res
        l,r=0,len(s)-1
        while l<=r:
            if s[l].lower()==s[r].lower():
                l+=1
                r-=1
            else:
                return False
        return True 