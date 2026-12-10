class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        nums=sorted(set(nums))
        m=1
        res=1
        i=0
        
        while i< len(nums)-1:
            if nums[i]+1 == nums[i+1]:
                m=m+1
                res=max(res,m)
            else:
                
                m=1
              
            i+=1
        return res