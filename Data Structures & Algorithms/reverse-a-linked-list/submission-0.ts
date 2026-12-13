/**
 * Definition for singly-linked list.
 * class ListNode {
 *     constructor(val = 0, next = null) {
 *         this.val = val;
 *         this.next = next;
 *     }
 * }
 */

class Solution {
    /**
     * @param {ListNode} head
     * @return {ListNode}
     */
    reverseList(head: ListNode | null): ListNode | null {
        let previous: ListNode | null = null;
        let current: ListNode | null = head;

        while (current){
            let temp: ListNode | null = current.next;   // save forward
            current.next = previous;                    // reverse pointer   
            previous = current;                         // advance prev
            current = temp;                             // advance curr
        }
        return previous;
    }
}
