# Difficulty Rating Order
# Platform: CodeChef
# Difficulty: Easy
# Topics: Data Structures

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    idx = 1
    
    out = []
    for _ in range(T):
        N = int(data[idx])
        idx += 1
        arr = [int(data[idx + i]) for i in range(N)]
        idx += N
        
        is_non_decreasing = True
        for i in range(N - 1):
            if arr[i] > arr[i + 1]:
                is_non_decreasing = False
                break
                
        if is_non_decreasing:
            out.append("Yes")
        else:
            out.append("No")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()