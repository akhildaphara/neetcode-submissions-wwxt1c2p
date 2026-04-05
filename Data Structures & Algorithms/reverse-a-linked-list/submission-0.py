# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        ###
        ##  a -> b -> c -> d
        ##  temp = j.next
        #   j.next = a
        #   i = j
        #   j = temp
        # 

        if not head or not head.next:
            return head

        i, j = head, head.next
        i.next = None
        while j:
            temp = j.next
            j.next = i
            i = j
            j = temp
        return i  
        