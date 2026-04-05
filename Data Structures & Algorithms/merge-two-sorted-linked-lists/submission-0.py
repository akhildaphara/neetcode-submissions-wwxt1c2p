class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1: return list2
        if not list2: return list1
        ans = None
        l1, l2 = list1, list2
        if l1.val < l2.val:
            ans = l1
            l1 = l1.next
        else:
            ans = l2
            l2 = l2.next
        head = ans
        while l1 and l2:
            if l1.val < l2.val:
                head.next = l1
                l1 = l1.next
            else:
                head.next = l2
                l2 = l2.next
            head = head.next
        if l1:
            head.next = l1
        else:
            head.next = l2

        return ans