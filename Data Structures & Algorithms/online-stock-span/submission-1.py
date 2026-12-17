class StockSpanner:

    def __init__(self):
        self.prices = [100001]
        self.spans = [1]

    def next(self, price: int) -> int:
        i = 1

        while i < len(self.prices):

            if price < self.prices[-i]:
                break
            
            i += self.spans[-i]
        
        self.prices.append(price)
        self.spans.append(i)

        return i
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)