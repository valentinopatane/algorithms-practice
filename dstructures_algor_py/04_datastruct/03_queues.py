'''
Assignment

Complete the matchmake function that simulates users joining and leaving the matchmaking queue. The function should take a queue instance and a user tuple containing a name and action (either "join" or "leave"):

user = ('Bob', 'join')
user = ('Alice', 'leave')

For each call to matchmake:

    If the action is "leave", search the queue for the user and remove them if they are in the queue.
    If the action is "join", push the user's name onto the queue.
    Lastly, check if the queue has at least 4 users in it. If so, pop the first 2 users from the queue and return the following string:

"{user1} matched {user2}!"

Where user1 is the first user popped and user2 is the second user popped.

    If there were less than 4 users in the queue, return the following string: "No match found"

Assignment

Complete the matchmake function that simulates users joining and leaving the matchmaking queue. The function should take a queue instance and a user tuple containing a name and action (either "join" or "leave"):

user = ('Bob', 'join')
user = ('Alice', 'leave')

For each call to matchmake:

    If the action is "leave", search the queue for the user and remove them if they are in the queue.
    If the action is "join", push the user's name onto the queue.
    Lastly, check if the queue has at least 4 users in it. If so, pop the first 2 users from the queue and return the following string:

"{user1} matched {user2}!"

Where user1 is the first user popped and user2 is the second user popped.

    If there were less than 4 users in the queue, return the following string: "No match found"
'''
class Queue:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.insert(0, item)

    def pop(self):
        if len(self.items) == 0:
            return None
        temp = self.items[-1]
        del self.items[-1]
        return temp

    def peek(self):
        if len(self.items) == 0:
            return None
        return self.items[-1]

    def size(self):
        return len(self.items)

    def search_and_remove(self, item):
        if item not in self.items:
            return None
        self.items.remove(item)
        return item

    def __repr__(self):
        return f"[{', '.join(self.items)}]"

def matchmake(queue, user):
    if user[1] == "leave":
        queue.search_and_remove(user[0])
    if user[1] == "join":
        queue.push(user[0])
    if queue.size() >= 4:
        user1 = queue.pop()
        user2 = queue.pop()
        return f"{user1} matched {user2}!"
    else:
        return "No match found"
