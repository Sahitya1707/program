class ListNode:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next # pointer to the next listNode

head = ListNode(10)
second_node = ListNode(20)

head.next = second_node

third_node = ListNode(2)
second_node.next = third_node

# so for the loop 

current = head
i=0

while current is not None:
    print(current.val)
    i+=1
    current = current.next

print(i)
