class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def search(head, key):
    while head:
        if head.data == key:
            return True
        head = head.next
    return False

head = Node(1)
head.next = Node(2)

print("Found" if search(head, 2) else "Not Found")
