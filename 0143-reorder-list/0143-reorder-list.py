# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        #if 2 or less elements , return normal linkedlist head
        if not head or not head.next or not head.next.next:
            return head

        #finding middle element
        slow = head
        fast = head 
        prev = None
        while fast and fast.next:
            slow = slow.next 
            fast = fast.next.next

        #reversing the second half
        curr = slow.next
        slow.next = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        front = head
        back = prev
        while back:
            fronttemp = front.next
            backtemp = back.next
            front.next = back
            back.next = fronttemp
            front = fronttemp
            back = backtemp

        return head