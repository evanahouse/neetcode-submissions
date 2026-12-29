# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    # recursive implementation - not best space complexity but still worth solving for practice
    # T O(n)
    # Space O(n) - recursion stack
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Subproblem: reverse the suffix starting at head.next.
        #   - Its return value is the new head of the whole list.
        #   - The old head.next is now the TAIL of the reversed suffix,
        #     so attach head there via head.next.next = head, then
        #     sever head.next to make head the new tail.
        # Guard: empty input -> None (never hit by the inner recursion, which
        # bottoms out at the last node where head.next is None).
        if not head:
            return None

        newHead = head

        if head.next:
            # 1. Recurse down. Base case is the last node (head.next is None),
            #    where this block is skipped and no recursive call is made.
            newHead = self.reverseList(head.next)

            # 4. On the way back up, reverse the link between head and head.next:
            #    make head.next point back at head
            head.next.next = head

        # 2. Sever head's old forward link; the outer recursion frame will
        #    reconnect this node correctly via head.next.next = head
        #    (except the true tail = original head, which should point to None)
        head.next = None

        # 3. newHead is only a return-value placeholder; it always resolves to
        #    the last node of the original list (the base case) as calls unwind
        return newHead


# EXAMPLE [1,2,3]

# START
# newHead = 1
#
# head.next = 2, so recurse:  PENDING -> 3
#   head.next.next = head      PENDING -> set 2's next to 1
#   head.next = None           PENDING -> set 1's next to None
#   return newHead             PENDING -> 3

# reverseList(head = 2)
# newHead = 2
# head.next = 3, so recurse:   PENDING -> 3
#   head.next.next = head      PENDING -> flip: 3's next = 2
#   head.next = None           PENDING -> temporarily set 2's next to None
#   return newHead             PENDING -> 3

# reverseList(head = 3)   <- BASE CASE (head.next is None, recursion stops)
# newHead = 3
# head.next = None  (no recursion)
# head.next = None
# return 3   <- newHead

# UNWIND (same pattern repeats for each frame on the way up):
#   frame(head=2): 3.next = 2, 2.next = None, return 3
#   frame(head=1): 2.next = 1, 1.next = None, return 3
# Result: 3 -> 2 -> 1 -> None