# Favourite Numbers
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts, Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    results = []
    
    for i in range(1, T + 1):
        A = int(data[i])
        
        alice_likes = (A % 2 == 0) and (A % 7 == 0)
        bob_likes = (A % 2 != 0) and (A % 9 == 0)
        
        if alice_likes:
            results.append("Alice")
        elif bob_likes:
            results.append("Bob")
        else:
            results.append("Charlie")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()