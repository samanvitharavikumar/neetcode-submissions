class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
  # Input: nums = [1,2,4,6]
        postfix,prefix=1,1
        result=[1]*len(nums)
        #result=[1,1,1,1]
        for i in range(len(nums)):
            result[i] = prefix
            prefix = prefix * nums[i]
            #result[0]=1
            #prefix=1*1=1
            #final result=[1,1,2,8]
        for i in range (len(nums)-1,-1,-1):
            result[i]=result[i]*postfix
            postfix=postfix * nums[i]
            
        return result