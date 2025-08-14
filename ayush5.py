class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def nth_from_end(head, n):
    first = head
    second = head
    for _ in range(n):
        if not first:
            return None
        first = first.next
    while first:
        first = first.next
        second = second.next
    return second.data

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)

print(nth_from_end(head, 2))
