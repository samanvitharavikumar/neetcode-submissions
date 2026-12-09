class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l=0
        seen=set()
        count={}
        max_freq=0
        longest=0
        #xyyx k=2
        for r in range(len(s)):
            count[s[r]]=1+count.get(s[r],0) #r starts from 0
            max_freq = max(max_freq, count[s[r]]) #freq of element
            #count[x]=1 max=1
           #count[y]=1 max=1
           #count y=2 max=2
            #count x=2, max=2
            #max=2
            while (r - l + 1) - max_freq > k: #total size of yhr word-max freq of repeated chars gives the number pf replacements 
                #r=3,l=0 max freq is 2   
                count[s[l]]-=1
                l+=1     
            #Here s[l] means s[0], which is x.
            longest = max(longest, r - l + 1)    
        return longest
