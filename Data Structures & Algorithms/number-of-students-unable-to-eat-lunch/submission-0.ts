class Solution {
    /**
     * @param {number[]} students
     * @param {number[]} sandwiches
     * @return {number}
     */
    countStudents(students: number[], sandwiches: number[]): number {
        let hungryStudents = students.length;
        let studentPreferences = new Int32Array(2);
        for (let student of students) {
            studentPreferences[student]++; // [<#_PREFERS_CIRCULAR>,<#_PREFERS_SQUARE>]
        }
        for (let sandwich of sandwiches) {
            if (studentPreferences[sandwich] > 0) {
                studentPreferences[sandwich]--;
                hungryStudents--;
            } else {
                break;
            }
        }
        return hungryStudents;
    }
}

// T O(n) - 2 linear passes over sandwiches and students
// M O(1) - fixed array size of length 2
