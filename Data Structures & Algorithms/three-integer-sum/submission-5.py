class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res=[]
        nums=sorted(nums)
        print(nums)
        for i in range(len(nums)):
            l,r=i+1,len(nums)-1
            while l<r :
                if nums[i]+nums[l]+nums[r] ==0 and i!=l and i!=r:
                    res.append(tuple(sorted([nums[i],nums[l],nums[r]])))
                    l+=1
                    r-=1
                elif nums[i]+nums[l]+nums[r]>0:
                    r-=1
                else:
                    l+=1
            
        return list(set(res))
                    
