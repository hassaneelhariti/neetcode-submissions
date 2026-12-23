class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        op=set(['+','-','*','/'])
        st=[]
        
        for t in tokens:
            if t not in op:
                st.append(int(t))
                continue
            
            if t=='-':
                op1=st.pop()
                op2=st.pop()
                st.append(op2-op1)
            if t=='+':
                st.append(st.pop()+st.pop())
            if t=='*':
                st.append(st.pop()*st.pop())
            if t=='/':
                op1=st.pop()
                op2=st.pop()
                st.append(int(op2/op1))

            
        return st.pop()
            
