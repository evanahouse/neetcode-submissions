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
     * @param {ListNode} list1
     * @param {ListNode} list2
     * @return {ListNode}
     */
    mergeTwoLists(list1: ListNode | null, list2: ListNode | null): ListNode {
        const dummy = new ListNode(0);
        let node = dummy; // node === dummy, { val: 0, next: null }

        while (list1 && list2) {
            if (list1.val < list2.val) {
                node.next = list1;
                // set new head of list1
                list1 = list1.next;
            } else {
                node.next = list2;
                // set new head of list2
                list2 = list2.next;
            }
            // prepare loop for next node
            node = node.next;
        }
        if (list1) {
            node.next = list1;
        }
        if (list2) {
            node.next = list2;
        }
        // return head
        return dummy.next;
    }
}

// iteration: T O(n + m), M O(1)
// where n is the length of list1 and m is length of list2
