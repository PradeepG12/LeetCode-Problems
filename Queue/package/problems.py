from collections import deque

# Queue using Stack
class MyQueue:

    def __init__(self):
        self.queue = deque()

    def push(self, x: int) -> None:
        self.queue.append(x)

    def pop(self) -> int:
        if self.empty():
            return None
        return self.queue.popleft()

    def peek(self) -> int:
        if self.empty():
            return None
        return self.queue[0]

    def empty(self) -> bool:
        return len(self.queue) == 0

obj = MyQueue()
obj.push(20)
param_2 = obj.pop()
print(param_2)
param_3 = obj.peek()
print(param_3)
param_4 = obj.empty()
print(param_4)
# q = MyQueue()
# q.push(10)
# q.push(20)
# print(q.peek())   # 10
# print(q.pop())    # 10
# print(q.empty())  # False
# print(q.pop())    # 20
# print(q.empty())