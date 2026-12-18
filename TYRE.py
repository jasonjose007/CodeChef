# Tyre problem
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Basic Math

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
        M = int(input_data[idx+1])
        idx += 2
        
        total_tyres = 2 * N + 4 * M
        out.append(str(total_tyres))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()