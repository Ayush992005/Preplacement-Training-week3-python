class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def print_linked_list(head):
    while head:
        print(head.data)
        head = head.next

head = Node(1)
head.next = Node(2)

print_linked_list(head)
