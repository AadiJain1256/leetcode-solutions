class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
            values=set(nums)
            for num in nums:
                rev=int(str(num)[::-1])

                if rev not in values:
                    return num
            return -1