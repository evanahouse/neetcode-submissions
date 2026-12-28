class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # replace rightmost element with -1
        max_element = -1
        # start from last index
        # assign value @ index to max value of those to the right
        for i in range(len(arr) - 1, -1, -1):
            arr[i], max_element = max_element, max(max_element, arr[i])
        return arr

# T: O(n)
# M: O(1)