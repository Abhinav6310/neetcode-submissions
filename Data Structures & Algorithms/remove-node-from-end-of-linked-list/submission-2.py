# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        dummy = ListNode(val = 0,next = head)
        fast = dummy
        slow = dummy
        while fast.next !=None:
            n-=1
            if n<0:
                slow = slow.next
            fast = fast.next
        if slow.next!=None :
            temp = slow.next
            slow.next = temp.next
            temp = None
        return dummy.next
        