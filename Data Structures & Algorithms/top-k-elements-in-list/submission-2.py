class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #nums = [1, 1, 1, 2, 2, 3]
        #k = 2
        #We want 2 of the most frequent numbers → [1, 2].
        count={}
        freq=[[] for i in range (len(nums)+1)]
        #freq=[[],[],[]] empty array
        for n in nums: 
            #n is 1
            count[n]=1+count.get(n,0)
            #cpunt[1]=3
            #count[2]=2
            #count[3]=1
        #count={1:3,2:2,3:1}
        for n, f in count.items():
            #n=1,f=3
            freq[f].append(n)
            #freq is an array
            #freq[3].append(1)
            #freq=[[],[3],[2],[1],[],[],[]] finally
        res=[]
        for i in range (len(freq)-1,-1,-1):
            #backwardsfrom index 6
            for n in freq[i]: 
                res.append(n)
                #so n=1. if n is in freq[6,5,4..] its in freq[3]
                #res.append(1) so res=[1]
                if len(res)==k:

                     return res        

