class Solution:
    def isValid(self, s: str) -> bool:
        dic={')':'(',']':'[','}':'{'}
        st=[]
        if len(s)==1:
            return False
        for i in s:
            if i in dic.keys() and st:
                if st.pop() !=dic[i]:
                    return False
            else: 
                st.append(i)
        if len(st)>0:
            return False
        return True
            