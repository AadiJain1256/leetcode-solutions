from math import lcm
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab,bc,ca=lcm(a,b),lcm(b,c),lcm(c,a)
        abc=lcm(ab,c)
        def count(x):
            return (x//a + x//b + x//c - x//ab - x//bc  - x//ca + x//abc)

        low=1
        high=min(a,b,c)*n
        while(low<high):
            mid=low+(high-low)//2
            if count(mid) >= n:
                high=mid
            else:
                low=mid+1
        return low
