class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        nums=list(sorted(set(nums)))
        m=0
        res=[0]
        i=0
        
        while i< len(nums)-1:
            if nums[i]+1 == nums[i+1]:
                m=m+1
            else:
                res.append(m)
                m=0
              
            i+=1
        return max(max(res),m)+1