# Transform the Expression
# Platform: CodeChef
# Difficulty: Medium
# Topics: Data Structures

import sys

def solve():
    input = sys.stdin.read
    data = input().splitlines()
    if not data:
        return
    
    t = int(data[0])
    results = []
    
    precedence = {
        '+': 1,
        '-': 1,
        '*': 2,
        '/': 2,
        '^': 3
    }
    
    for i in range(1, t + 1):
        if i >= len(data):
            break
        expr = data[i].strip()
        stack = []
        output = []
        
        for char in expr:
            if char.isalpha():
                output.append(char)
            elif char == '(':
                stack.append(char)
            elif char == ')':
                while stack and stack[-1] != '(':
                    output.append(stack.pop())
                if stack and stack[-1] == '(':
                    stack.pop()
            else: # Operator
                while (stack and stack[-1] != '(' and 
                       stack[-1] in precedence and 
                       precedence[stack[-1]] >= precedence.get(char, 0)):
                    output.append(stack.pop())
                stack.append(char)
                
        while stack:
            output.append(stack.pop())
            
        results.append("".join(output))
        
    print("\n".join(results))

if __name__ == '__main__':
    solve()