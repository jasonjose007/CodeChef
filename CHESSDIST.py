# Chessboard Distance
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    idx = 1
    out = []
    
    for _ in range(t):
        x1 = int(data[idx])
        y1 = int(data[idx+1])
        x2 = int(data[idx+2])
        y2 = int(data[idx+3])
        idx += 4
        
        dist = max(abs(x1 - x2), abs(y1 - y2))
        out.append(str(dist))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()