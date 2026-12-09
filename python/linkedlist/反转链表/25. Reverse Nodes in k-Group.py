'''
25. Reverse Nodes in k-Group
Solved
Hard
Topics
conpanies icon
Companies
Given the head of a linked list, reverse the nodes of the list k at a time, and 
return the modified list.
k is a positive integer and is less than or equal to the length of the linked list. 
If the number of nodes is not a multiple of k then left-out nodes, in the end,
 should remain as it is.

You may not alter the values in the list's nodes, only nodes themselves may be changed.

 

Example 1:


Input: head = [1,2,3,4,5], k = 2
Output: [2,1,4,3,5]
Example 2:


Input: head = [1,2,3,4,5], k = 3
Output: [3,2,1,4,5]
 

Constraints:

The number of nodes in the list is n.
1 <= k <= n <= 5000
0 <= Node.val <= 1000
 

Follow-up: Can you solve the problem in O(1) extra memory space?


'''

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    #medium
    #linkedlist
    #time:On
    #space:O1
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # 统计节点个数
        n = 0
        cur = head
        while cur:
            n += 1
            cur = cur.next

        prev = None
        p0= dummy = ListNode(0, next = head)
        cur = head

        #recursively process k times:
        while n >= k:
            n -= k
            for _ in range(k):
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt

            #cur = 4,prev = 3
            nxt = p0.next
            nxt.next = cur
            p0.next = prev
            p0 = nxt

        return dummy.next

