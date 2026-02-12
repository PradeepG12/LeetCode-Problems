"""
push(4)
push(14)
push(24)
push(34)
top()
size()
pop()
"""

class Queue:
    def __init__(self):
        self.queue = []
        self.front = -1
        self.rear = -1

    def push(self, data):
        if self.front == -1:
            self.front = 0
            self.rear = 0
        else:
            self.rear += 1
        self.queue.append(data)

    def top(self):
        if self.front == -1:
            return "Queue is Empty"
        return self.queue[self.front]
    
    def q_pop(self):
        if self.front == -1:
            return "Queue is Empty"
        self.front += 1
        return 
