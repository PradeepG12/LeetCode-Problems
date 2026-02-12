"""
Input: s = "()"
Output: true

Input: s = "()[]{}"
Output: true

Input: s = "(]"
Output: false

Input: s = "([])"
Output: true
"""

def isValid(string: str) -> bool:
    stack = []
    map = {'(':')','{':'}','[':']'}

    for char in string:
        if char in map:
            stack.append(char)
        elif char in map.values():
            if not stack or char != map[stack[-1]]:
                return False
            stack.pop()
    return not stack

print(isValid("()"))
print()
print(isValid("(){}[]"))
print()
print(isValid("([])"))
print()
print(isValid("(}"))
