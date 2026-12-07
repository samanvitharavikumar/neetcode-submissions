class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
      #sum of 3 nums in this must be 0
        nums.sort() #nums = [-1, -1, 0, 1, 2,-4]
        res=[]
        i=0
        for i in range(len(nums)):
            if i>0 and nums[i]==nums[i-1]:
                continue
            #Everything below continue in that iteration is skipped
            l=i+1 #l=-1
            r=len(nums)-1 #r=2
            while l<r:
                total=nums[i]+nums[l]+nums[r]    
                #total=-4+-1+2=-3
                if total==0:
                    res.append([nums[i], nums[l], nums[r]])
                    l+=1
                    r-=1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                    while l < r and nums[r] == nums[r+1]:
                        r -= 1
                elif total<0:
                    l+=1
                else:
                    r-=1
        return res        
                    