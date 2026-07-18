from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for x in range(0,len(nums)):
            for y in range(0, len(nums)):
                if x == y:
                    next
                else:
                    if nums[x] + nums[y] == target:
                        return [x,y] 
        

sol = Solution()

print(sol.twoSum([2, 7, 11, 15], 9))
print(sol.twoSum([3,2,4], 6))
print(sol.twoSum([3,3], 6))