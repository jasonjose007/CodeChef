# Profit Increment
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
    idx = 1
    out = []
    
    for _ in range(T):
        X = int(data[idx])
        Y = int(data[idx+1])
        idx += 2
        
        # Increase selling price by 10%
        # Increase in selling price = 0.10 * X
        # Since buying price is constant, new profit = old profit + increase in selling price
        new_profit = Y + int(0.10 * X)
        out.append(str(new_profit))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()