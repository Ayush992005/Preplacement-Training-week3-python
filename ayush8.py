class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def reverse(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev

def print_list(head):
    while head:
        print(head.data, end=" ")
        head = head.next

head = Node(1)
head.next = Node(2)

head = reverse(head)
print_list(head)
