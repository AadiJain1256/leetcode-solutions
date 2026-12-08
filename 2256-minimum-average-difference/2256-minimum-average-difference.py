class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        main_diff=float('inf')
        total=sum(nums)
        left_sum=0
        right_sum=0
        left_avg=0
        right_avg=0
        for i in range(len(nums)):
            left_sum+=nums[i]
            right_sum=total-left_sum
            left_avg=left_sum//(i+1)
            if i==len(nums)-1:
                right_avg=0
            else:
                right_avg=right_sum//(len(nums)-1-i)
            diff=abs(left_avg-right_avg)
            if diff<main_diff:
                main_diff=diff
                ans=i
        return ans