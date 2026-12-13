class Solution {
    /**
     * @param {string[]} operations
     * @return {number}
     */
    calPoints(operations: string[]): number {
        let stack: number[] = [];
        for (const operation of operations){
            if(operation === '+'){
                stack.push(stack[stack.length - 1] + stack[stack.length - 2]) 
            } else if (operation === 'D') {
                stack.push(2 * stack[stack.length - 1])
            } else if (operation === 'C') {
                stack.pop()
            } else {
                stack.push(parseInt(operation))
            }
        }
        return stack.reduce((current, value) => current + value, 0)
    }
}
// Complexity:
// Time: O(n) => single pass over operations, plus O(n) reduce
// Space: O(n) => stack holds up to n scores