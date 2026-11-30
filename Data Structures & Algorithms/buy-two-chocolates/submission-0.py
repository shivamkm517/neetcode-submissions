class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        temp = money
        prices.sort()
        count = 0
        for i in range(2):
            if prices[i] <= temp:
                temp -= prices[i]
                count += 1
            
        if count == 2:
            return temp
        else:
            return money