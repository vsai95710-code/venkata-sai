# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def removeNthFromEnd(self, head, n):
        dummy = ListNode(0, head)
        fast = dummy
        slow = dummy
        
        # Advance fast pointer so there is a gap of n nodes between slow and fast
        for _ in range(n + 1):
            fast = fast.next
            
        # Move both pointers together until fast reaches the end
        while fast:
            fast = fast.next
            slow = slow.next
            
        # Skip the nth node from the end
        slow.next = slow.next.next
        
        return dummy.next
