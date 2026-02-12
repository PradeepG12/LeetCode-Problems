# stack = []

# stack.append(5)
# stack.append(10)
# stack.append(15)
# print(stack)
# stack.pop()
# print(stack)

# if not stack:
#     print("No")
# else:
#     print(stack[-1])

string = "hello"
stack = []
for i in string:
    stack.append(i)
print(stack)
rev_s = ""
while stack:
    rev_s += stack.pop()
print(rev_s)