# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:

        #another solution:not creating new node, sort the node using the original node
        
        cur = head
        dummy = ListNode(0,head)
        while cur and cur.next:
            #if the cur val order is increasing, then keep going
            if cur.val <= cur.next.val:
                cur = cur.next 
            
            else:
                temp = cur.next
                cur.next = cur.next.next #跳过temp的存的节点
                prev = dummy

                while prev.next and prev.next.val <= temp.val:
                    prev = prev.next

                #otherwise:
                #修改节点要先修改新节点后面的节点。再接上前面的
                temp.next = prev.next
                prev.next = temp

        return dummy.next

''' cur = head
        arr = []

        while cur:
            arr.append(cur.val)
            cur = cur.next

        if not arr:
            return None

        arr.sort()

        new_head = ListNode(arr[0])
        cur = new_head

        for i in range(1, len(arr)):
            new_node = ListNode(arr[i])
            cur.next = new_node
            cur = new_node

        return new_head
'''


