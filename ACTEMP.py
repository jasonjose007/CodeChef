# Air Conditioner Temperature
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    idx = 1
    
    results = []
    for _ in range(T):
        A = int(input_data[idx])
        B = int(input_data[idx+1])
        C = int(input_data[idx+2])
        idx += 3
        
        # Alice wants temp >= A
        # Bob wants temp <= B
        # Charlie wants temp >= C
        # So we need max(A, C) <= B
        if max(A, C) <= B:
            results.append("Yes")
        else:
            results.append("No")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()