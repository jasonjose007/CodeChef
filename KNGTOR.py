# Tour of King
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    results = []
    
    idx = 1
    for _ in range(T):
        N = int(data[idx])
        M = int(data[idx+1])
        idx += 2
        
        max_people = N * 5 + M * 7
        results.append(str(max_people))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()