class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        m=len(nums)+1
        res1=0
        for i in range(m):
            res1+=i
        res2=0
        for i in nums:
            res2+=i
        return res1-res2