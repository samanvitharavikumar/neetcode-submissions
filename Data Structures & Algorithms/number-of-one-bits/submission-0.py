class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        while n:
            n = n & (n - 1) #& represents bitwise and nad n gets converted into bits 
            count += 1 #so as long as n is not 0, count gets updated

        return count