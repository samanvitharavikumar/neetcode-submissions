class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #s = "zxyzxyz
        seen=set() 
        l=0
        longest=0
        for r in range(len(s)):
            while s[r] in seen: #s[r]=z. z isnt in seen so we add it to seen.
                seen.remove(s[l])
                l+=1
            seen.add(s[r])    
            longest = max(longest, r - l + 1)
            #longest=0, r-l+1 so r is 0,l=0 
        return longest
#when r is 3, s[r]=z. is s[r] in seen? yes so s[l] is removed s[l] is the first index value which is z again. then we increment l so l=1.
#then seen gets (x,y,z). longest= (3,3-2+1)=3 again