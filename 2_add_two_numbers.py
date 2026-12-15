# Input: l1 = [2,4,3], l2 = [5,6,4]
# Output: [7,0,8]
# Explanation: 342 + 465 = 807.
# Example 2:
#
# Input: l1 = [0], l2 = [0]
# Output: [0]
# Example 3:
#
# Input: l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]
# Output: [8,9,9,9,0,0,0,1]

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        l1 = l1._list_node_to_array()
        l2 = l2._list_node_to_array()
        temp1 = []
        for i in range(len(l1)):
            if len(l1) > 0:
                data1 = l1.pop(-1)
                temp1.append(data1)
        temp2 = []
        for i in range(len(l2)):
            if len(l2) > 0:
                data2 = l2.pop(-1)
                temp2.append(data2)

        temp_text1 = ''.join(str(i) for i in temp1)
        temp_text2 = ''.join(str(i) for i in temp2)
        temp_sum = int(temp_text1) + int(temp_text2)
        result = [int(i) for i in str(temp_sum)]
        temp3 = []
        for i in range(len(result)):
            if len(result) > 0:
                data3 = result.pop(-1)
                temp3.append(data3)

        return ListNode._array_to_list_node(temp3)