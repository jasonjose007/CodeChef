# Sugarcane Juice Business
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
    for i in range(1, T + 1):
        N = int(data[i])
        total_income = N * 50
        sugarcane = total_income * 0.20
        salt_mint = total_income * 0.20
        rent = total_income * 0.30
        expenses = sugarcane + salt_mint + rent
        profit = int(total_income - expenses)
        results.append(str(profit))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()