class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        i = 0
        while True:
            val = nums[i]
            nums[i] = -1
            if nums[val]!=-1:
                i = val
            else:
                return val
        return -1