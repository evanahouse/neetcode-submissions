class Solution:
    # every input has only one pair of indices
    # i != j

    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices = {} # { <value>: <index> }
        
        for i, num in enumerate(nums):
            indices[num] = i

        for i, num in enumerate(nums):
            difference = target - num
            if difference in indices and indices[difference] != i:
                return [i, indices[difference]]
        return []

# T: O(2n) -> O(n)
# M: O(n)




