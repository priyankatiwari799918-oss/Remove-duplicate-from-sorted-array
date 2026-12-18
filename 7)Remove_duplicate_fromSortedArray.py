class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i = 0
        for j in range(1,len(nums)):
            if nums[j] != nums[i]:
                i+=1
                nums[i]=nums[j]
        return i+1
obj = Solution()
print(obj.removeDuplicates(nums=[1,1,2,3,3,4,4,]))