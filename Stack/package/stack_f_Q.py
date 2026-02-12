# class MyStack:

#     def __init__(self):
#         self.stack = []

#     def push(self, x: int) -> None:
#         if self.empty():
#             val = (x,x)
#         else:
#             val = (x,min(x,self.stack[-1][1]))
#         self.stack.append(val)

#     def pop(self) -> int:
#         if not self.stack:
#             return None
#         return self.stack.pop()

#     def top(self) -> int:
#         if not self.stack:
#             return None
#         return self.stack[-1][0]

#     def empty(self) -> bool:
#         return len(self.stack) == 0
    
#     def get_min(self) -> int:
#         return self.stack[-1][1]
    
#     def diplay(self) -> list:
#         print(self.stack)
class MyStack:

    def __init__(self):
        self.stack = []
        self.mini = float('inf')

    def push(self, x: int) -> None:
        if self.empty():
            self.stack.append(x)
            self.mini = x
        else:
            if x < self.mini:
                self.stack.append(2 * x - self.mini)
                self.mini = x
            else:
                self.stack.append(x)
    
    def push_from_LL(self, node):

        head = node
        while head.next:
            self.stack.append(head.data)
            head = head.next

    def pop(self) -> int:
        if not self.stack:
            return -1
        val = self.stack.pop()
        if val < self.mini:
            self.mini = 2 * self.mini - val

    def top(self) -> int:

        if not self.stack:
            return None 
        val = self.stack[-1]
        if val < self.mini:
            return self.mini
        return val

    def empty(self) -> bool:
        return len(self.stack) == 0
    
    def get_min(self) -> int:
        return self.mini
    
    def diplay(self) -> list:
        print(self.stack)
    
obj = MyStack()
obj.push(10)
obj.push(20)
obj.push(30)
obj.diplay()
print("min : ",obj.get_min())
obj.pop()
obj.diplay()
print("top : ",obj.top())
print("min : ",obj.get_min())

