class Solution:
    def isPalindrome(self, s: str) -> bool:
        l=0
        r=len(s)-1
        #mala yalam
        while l<r: #l and l
            if not s[l].isalnum(): #l is alnum. if not true=false. since its false continue to r same thing with r
                l+=1
                continue
            if not s[r].isalnum():
                r-=1
                continue
            if s[l].lower()!=s[r].lower():   #thye are equal so increment l decrement r
                return False
            l+=1
            r-=1
        return True        