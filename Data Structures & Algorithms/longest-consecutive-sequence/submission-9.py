class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest=0
        numset=set(nums)
         #nums=[100, 4, 200, 1, 3, 2]
        #numset={100,4,200,1,3,2}
        for n in nums: 
            if (n-1) not in numset:
                length=0
                while(n+length) in numset:
                    length+=1
                    longest=max(longest,length)   
        return longest    