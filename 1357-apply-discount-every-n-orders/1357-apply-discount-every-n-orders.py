class Cashier:
    dicta={}
    cust=0
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.discount=discount
        for i in range(len(products)):
            self.dicta[products[i]]=prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float: 
        self.cust+=1
        bill=0
        
        for j in range(len(product)):
            bill+=amount[j]*self.dicta[product[j]]
        
        if self.cust % self.n==0:
            bill=bill*((100-self.discount)/100)

        return bill
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)