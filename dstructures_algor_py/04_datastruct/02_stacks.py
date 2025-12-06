'''
Assignment

Complete the is_balanced function.

It takes a string as input and returns True if the parentheses in the string are balanced, and False otherwise.
You only need to consider the characters ( and ) for this challenge.
'''
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def size(self):
        return len(self.items)

    def peek(self):
        if len(self.items) == 0:
            return None
        return self.items[-1]

    def pop(self):
        if len(self.items) == 0:
            return None
        item = self.items[-1]
        del self.items[-1]
        return item


def is_balanced(input_str):
    s = Stack()
    input_list = list(input_str)
    for c in input_list:
        if c == "(":
            s.push(c)
        elif c == ")" and s.size() == 0:
            return False
        elif c == ")" and s.size() != 0:
            s.pop()
    if s.size() != 0:
        return False
    else:
        return True
