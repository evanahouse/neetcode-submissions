class Solution {
    /**
     * @param {string} s
     * @return {boolean}
     */
    isValid(s: string): boolean {
        const stack: string[] = [];
        const map: Record<string, string> = { "}": "{", "]": "[", ")": "(" };

        for (const char of s) {
            if (!(char in map)) {
                stack.push(char);
            } else if (stack.pop() !== map[char]) {
                return false;
            }
        }

        return stack.length === 0;
    }
}

// T O(n), M O(n) where n is length of given string