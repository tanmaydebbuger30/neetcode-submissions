# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        dummy = ListNode(0)
        dummy.next = head
        curr = head

        while curr:
            count+=1
            curr = curr.next

        element_to_remove = count - n

        curr = dummy

        for i in range(element_to_remove):
            curr = curr.next

        curr.next = curr.next.next

        return dummy.next

        


        