class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res=0
        buy=prices[0] #10
        for p in prices:
            if p<buy: #is 10<10? no
                buy=p
            else:
                res=max(res,p-buy)  #res=max(0,0)
        return res
       