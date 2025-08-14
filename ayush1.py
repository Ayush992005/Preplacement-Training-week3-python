class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def insert(head, data):
    new_node = Node(data)
    new_node.next = head
    return new_node

def print_list(head):
    while head:
        print(head.data, end=" ")
        head = head.next

head = None
head = insert(head, 3)
head = insert(head, 2)
head = insert(head, 1)
print_list(head)
