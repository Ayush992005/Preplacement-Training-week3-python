class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def insert_middle(head, data):
    slow = head
    fast = head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    new_node = Node(data)
    new_node.next = slow.next
    slow.next = new_node

def print_list(head):
    while head:
        print(head.data, end=" ")
        head = head.next

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)

insert_middle(head, 99)
print_list(head)
