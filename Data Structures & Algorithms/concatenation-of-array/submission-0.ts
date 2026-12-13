class Solution {
    /**
     * @param {number[]} nums
     * @return {number[]}
     */
    getConcatenation(nums: number[]): number[] {
    const n = nums.length;
    const ans = new Array<number>(2 * n); //preallocation prevents regrowth of array size
    for (let i = 0; i < n; i++) {
        ans[i] = nums[i];
        ans[i + n] = nums[i]; // no growth (writing by index)
    }
    return ans;
}
}
