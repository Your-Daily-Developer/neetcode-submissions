# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        answer_list = []
        while head is not None:
            answer_list.append(head.val)
            head = head.next

        return answer_list == answer_list[::-1]
