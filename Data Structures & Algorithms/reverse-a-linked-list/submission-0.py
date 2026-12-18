# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
  def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
    if not head:
      return head

    res = []
    curr = head

    while curr:
      res.append(curr.val)
      curr = curr.next

    # prev =
    reversed_head = ListNode(res.pop())
    curr = reversed_head
    while res:
      curr.next = ListNode(res.pop())
      curr = curr.next
      print(curr.val)

    return reversed_head
