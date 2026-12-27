# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def rotateRight(self, head, k):
        if not head or not head.next or k == 0:
            return head

        # 1. Find the length and the current tail
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1

        # 2. Reduce k to avoid full-circle rotations
        k %= length
        if k == 0:
            return head

        # 3. Connect tail to head to make a cycle
        tail.next = head

        # 4. Find the new tail: (length - k) steps from current tail
        steps_to_new_tail = length - k
        new_tail = tail
        for _ in range(steps_to_new_tail):
            new_tail = new_tail.next

        # 5. Break the cycle and return the new head
        new_head = new_tail.next
        new_tail.next = None

        return new_head
