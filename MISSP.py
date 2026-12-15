# Chef and Dolls
# Platform: CodeChef
# Difficulty: Medium
# Topics: Data Structures, Arrays, Mathematics, Modular Arithmetic

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    idx = 1
    
    out = []
    for _ in range(T):
        N = int(input_data[idx])
        idx += 1
        
        ans = 0
        for _ in range(N):
            ans ^= int(input_data[idx])
            idx += 1
        out.append(str(ans))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()