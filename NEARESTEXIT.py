# Nearest Exit
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    results = []
    
    for i in range(1, T + 1):
        X = int(data[i])
        # Distance to LEFT exit (seat 1) is X - 1
        # Distance to RIGHT exit (seat 100) is 100 - X
        dist_left = X - 1
        dist_right = 100 - X
        
        if dist_left < dist_right:
            results.append("LEFT")
        else:
            results.append("RIGHT")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()