# Factorial
# Platform: CodeChef
# Difficulty: Medium
# Topics: Mathematics, Basic Math

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    out = []
    
    for i in range(1, T + 1):
        N = int(input_data[i])
        zeros = 0
        divisor = 5
        while N >= divisor:
            zeros += N // divisor
            divisor *= 5
        out.append(str(zeros))
        
    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    solve()