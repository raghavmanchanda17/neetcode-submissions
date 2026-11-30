# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head=ListNode()
        l3 = ListNode()
        head.next=l3
        carry=0
        while(l1 or l2 or carry!=0):
            l1_value = l1.val if l1 else 0
            l2_value = l2.val if l2 else 0
            l3.val = l1_value + l2_value
            if carry == 1:
                l3.val += 1
            carry = l3.val//10
            l3.val %=10
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            l3.next = ListNode() if l1 or l2 or carry!=0 else None
            l3=l3.next
        return head.next