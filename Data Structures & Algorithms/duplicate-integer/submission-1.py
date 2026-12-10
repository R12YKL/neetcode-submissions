class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()#sorting array 
        size = len(nums)#finding size of array
        for i in range(1,size):## int i in the range of 1 and the amount of numebrs int he array 
            if nums[i] == nums[i - 1]:
                return True
        return False
