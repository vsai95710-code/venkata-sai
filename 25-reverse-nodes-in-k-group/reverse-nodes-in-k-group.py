# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def reverseKGroup(self, head, k):
        dummy = ListNode(0, head)
        group_prev = dummy
        
        while True:
            # Find the kth node from group_prev
            kth = self.getKth(group_prev, k)
            if not kth:
                break
            group_next = kth.next
            
            # Reverse the current group of k nodes
            prev, curr = kth.next, group_prev.next
            while curr != group_next:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp
                
            # Reconnect the reversed group with the previous part of the list
            tmp = group_prev.next
            group_prev.next = kth
            group_prev = tmp
            
        return dummy.next
        
    def getKth(self, curr, k):
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr
