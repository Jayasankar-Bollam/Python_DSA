# class Solution:
#     def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
#         # Step 1: Read list 1 into a number
#         num1, place = 0, 1
#         while l1:
#             num1 += l1.val * place   # digit times its place value (1, 10, 100...)
#             place *= 10
#             l1 = l1.next

#         # Step 2: Read list 2 into a number
#         num2, place = 0, 1
#         while l2:
#             num2 += l2.val * place
#             place *= 10
#             l2 = l2.next

#         # Step 3: Add the two numbers
#         total = num1 + num2

#         # Step 4: Build the answer list from the digits (smallest digit first)
#         dummy = ListNode(0)
#         curr = dummy
#         if total == 0:
#             return ListNode(0)       # special case: sum is 0
#         while total > 0:
#             curr.next = ListNode(total % 10)  # last digit
#             curr = curr.next
#             total //= 10                      # drop the last digit
#         return dummy.next

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy = ListNode(0)   # placeholder so we don't handle the head separately
        curr = dummy
        carry = 0
 
        # Keep going while any list has nodes OR a carry is left
        while l1 or l2 or carry:
            # Take the digit if the node exists, otherwise use 0
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0

            total = v1 + v2 + carry
            carry = total // 10          # 1 if total >= 10, else 0
            digit = total % 10           # the digit to store

            curr.next = ListNode(digit)  # add new node to the answer
            curr = curr.next

            # Move forward only if the list still has nodes
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        return dummy.next


if __name__ == "__main__":
    l1 = ListNode(2, ListNode(4, ListNode(3)))
    l2 = ListNode(5, ListNode(6, ListNode(4)))

    result = Solution().addTwoNumbers(l1, l2)
    answer = []
    while result:
        answer.append(result.val)
        result = result.next

    print(answer)