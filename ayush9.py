class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def add_lists(l1, l2):
    dummy = Node(0)
    curr = dummy
    carry = 0
    while l1 or l2 or carry:
        s = carry + (l1.data if l1 else 0) + (l2.data if l2 else 0)
        carry = s // 10
        curr.next = Node(s % 10)
        curr = curr.next
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    return dummy.next

def print_list(head):
    while head:
        print(head.data, end=" ")
        head = head.next

l1 = Node(2)
l1.next = Node(4)
l2 = Node(5)
l2.next = Node(6)

res = add_lists(l1, l2)
print_list(res)
