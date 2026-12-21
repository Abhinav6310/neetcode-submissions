class Solution:
    def countBits(self, n: int) -> List[int]:
        if n ==0:
            return [0]
        ans = [0]*(n+1)
        for i in range(1,n+1):
            a = i&1
            b = ans[i>>1]
            #print(i,a,b)
            ans[i] = a+b
        return ans