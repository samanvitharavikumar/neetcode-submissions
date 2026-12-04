class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        res = len(nums) 
        for i in range(len(nums)):
            res = res ^ i ^ nums[i]
        return res

        #nums = [3, 0, 1]
       # nums[0]=3,nums[1]=0,nums[2]=1
       # res=3 initially
       # res=3 xor 0 xor 3 which is 0
       # res= 0 xor 1 xor 0 which is 1
       # res=1 xor 2 xor 1 which is 2 so we return 2