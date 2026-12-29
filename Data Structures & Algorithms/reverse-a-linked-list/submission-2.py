# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    # Iterative reversal: walk the list once, flipping each node's next
    # pointer to point at the previous node.
    # T: O(n) - each node's pointer flipped once, O(1) per node
    # Space: O(1) - only two pointers (prev, current), no recursion stack
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current, prev = head, None
        while current:
            next_node = current.next  # save ref to next node before we overwrite it
            current.next = prev  # flip current node's pointer to point at prev
            prev, current = current, next_node

        # `current` has walked off the end (None); `prev` is the original tail,
        # now the head of the reversed list.
        return prev
