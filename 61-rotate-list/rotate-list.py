# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def rotateRight(self, head, k):
        if not head or not head.next or k == 0:
            return head
        
        # 1. Compute list length and locate the current tail
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1
            
        # 2. Reduce k modulo length; if 0, no rotation is needed
        k %= length
        if k == 0:
            return head
            
        # 3. Form a ring by connecting tail to head
        tail.next = head
        
        # 4. Walk (length - k - 1) steps from head to find the new tail
        steps_to_new_tail = length - k - 1
        new_tail = head
        for _ in range(steps_to_new_tail):
            new_tail = new_tail.next
            
        # 5. Break the ring and return the new head
        new_head = new_tail.next
        new_tail.next = None
        
        return new_head
