class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def delete_node(head, key):
    if head and head.data == key:
        return head.next
    prev = None
    curr = head
    while curr and curr.data != key:
        prev = curr
        curr = curr.next
    if curr:
        prev.next = curr.next
    return head

def print_list(head):
    while head:
        print(head.data, end=" ")
        head = head.next

head = Node(1)
head.next = Node(2)

head = delete_node(head, 2)
print_list(head)
