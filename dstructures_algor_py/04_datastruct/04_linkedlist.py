'''
Assignment

1. Complete the Node's constructor.

    Set its val field to the provided value.
    Set its next field to None.

Complete the Node's set_next method. It should set the next field to the provided node.

2. The LinkedList class is a wrapper class that uses the Node class we already wrote.

Complete the __init__ method. It should set the head field to None.

Complete the __iter__ method. It should be a generator function that yields each node in the linked list, from the head to the tail.
    Create a reference to the head node (e.g. node = self.head)
    Use a while loop to iterate over the linked list until node is None
        Yield the current node
        Set node to the next node

We need to change which node is the next to be yielded, but the set_next method of the Node class changes which is the next to be pointed to — don't use it!


3. Complete the add_to_tail method. It adds a new node to the end of the list and returns nothing.

    If there isn't a head node, set the new node as the head and be done.
    Otherwise, keep a reference to the "last" node in the list - start with it set to None.
    Iterate over the linked list (you can use a for loop now that you've added your own __iter__!)
        Update your "last" node reference to the current node
    Once you've iterated over the entire list, your "last" reference should be the last node in the list (the "tail"). Set the next field of the "last" node to the new node.


4. Complete the remove_from_head method. It should remove the first node from the list (the head) and return it.

    If the list is empty, just return None.
    The head should now point to the next node in the list (if there is one).
    The tail should be None if the list is now empty
    The old head's Node should no longer point to anything

'''


class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

    def set_next(self, node):
        self.next = node

    def __repr__(self):
        return self.val

class LLQueue:
    def remove_from_head(self):
        if self.head is None:
            return None
        if self.head.next is not None:
            temp = self.head
            self.head = self.head.next
            temp.next = None
            return temp
        else:
            temp = self.head
            self.head = None
            self.tail = None
            return temp

    def add_to_tail(self, node):
        if self.head is None:
            self.head = node
            self.tail = node
            return
        self.tail.set_next(node)
        self.tail = node

    def __init__(self):
        self.tail = None
        self.head = None

    def __iter__(self):
        node = self.head
        while node is not None:
            yield node
            node = node.next

    def __repr__(self):
        nodes = []
        for node in self:
            nodes.append(node.val)
        return " <- ".join(nodes)
