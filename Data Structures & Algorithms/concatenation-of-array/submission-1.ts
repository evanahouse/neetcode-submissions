class Solution {
    /**
     * @param {number[]} nums
     * @return {number[]}
     */
    getConcatenation(nums: number[]): number[] {
    // Simpler and easier to read/understand
    // Same O(n) space / O(n) time
    return nums.concat(nums);
  }
}
