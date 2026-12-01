# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        dummy = ListNode(1000, head)
        before = dummy

        while True:
            check = before

            for _ in range(k):
                check = check.next
                if not check:
                    return dummy.next

            start = before.next

            prev, curr = None, start

            for _ in range(k):
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp

            before.next = prev
            start.next = curr
            before = start

        return dummy.next                    
        