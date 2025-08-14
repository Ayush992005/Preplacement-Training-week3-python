class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def remove_loop(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            ptr1 = head
            while True:
                ptr2 = slow
                while ptr2.next != slow and ptr2.next != ptr1:
                    ptr2 = ptr2.next
                if ptr2.next == ptr1:
                    ptr2.next = None
                    return
                ptr1 = ptr1.next

head = Node(1)
head.next = Node(2)
head.next.next = head  # loop
remove_loop(head)
print("Loop Removed")
