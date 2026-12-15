class Solution:
    def reverseBits(self, n: int) -> int:
        ans = 0
        for i in range(32):
            val = (n>>i) & 1
            ans+= val<<(31-i)
        return ans