class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        max = len(nums)
        for i in range(max):
            if i < max:
                for j in range(i+1, max):
                    if (nums[i] + nums[j]) == target:
                        return [i, j]

# nums = [2,7,11,15], target = 9
# nums = [3,2,4], target = 6
# nums = [3,3], target = 6

