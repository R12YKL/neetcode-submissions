class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        size = len(nums)

        for i in range(size):
            for j in range(i + 1, size):#range is from the index of i first
                if nums[i] + nums[j] == target:
                    return [i, j] 
