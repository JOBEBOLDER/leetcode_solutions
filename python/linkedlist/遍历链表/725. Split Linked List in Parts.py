'''
Given the head of a singly linked list and an integer k, split the linked list into k consecutive linked list parts.

The length of each part should be as equal as possible: no two parts should have a size differing by more than one. This may lead to some parts being null.

The parts should be in the order of occurrence in the input list, and parts occurring earlier should always have a size greater than or equal to parts occurring later.

Return an array of the k parts.

 

Example 1:


Input: head = [1,2,3], k = 5
Output: [[1],[2],[3],[],[]]
Explanation:
The first element output[0] has output[0].val = 1, output[0].next = null.
The last element output[4] is null, but its string representation as a ListNode is [].
Example 2:


Input: head = [1,2,3,4,5,6,7,8,9,10], k = 3
Output: [[1,2,3,4],[5,6,7],[8,9,10]]
Explanation:
The input has been split into consecutive parts with size difference at most 1, and earlier parts are a larger size than the later parts.
 

Constraints:

The number of nodes in the list is in the range [0, 1000].
0 <= Node.val <= 1000
1 <= k <= 50
'''



# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def splitListToParts(self, head: Optional[ListNode], k: int) -> List[Optional[ListNode]]:
        # to iterate the linkedlist and make it into a array
        #and get the lenght of the array devide by k
            #- if length/k the remainder not 0,then assign the extra part from the begining 
        # assign the k parts to result list

        n = 0
        cur = head
        while cur:
            n += 1
            cur = cur.next

        #get the length
        base_size = n // k
        extra_size = n % k

        result = []
        cur = head

        for i in range(k):
            part_size = base_size + (1 if i < extra_size else 0)

            part_head = cur
            result.append(part_head)

            # 如果当前部分不为空，需要找到这部分的尾节点并断开连接
            if cur:
                for j in range(part_size - 1):
                    cur = cur.next

                # 断开与后面链表的连接
                if cur:
                    next_part = cur.next
                    cur.next = None
                    cur = next_part

        return result


            



