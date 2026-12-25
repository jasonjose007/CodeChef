# Codechef Airlines
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def main():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    idx = 1
    
    results = []
    for _ in range(T):
        X = int(data[idx])
        Y = int(data[idx+1])
        Z = int(data[idx+2])
        idx += 3
        
        max_capacity = 10 * X
        passengers_can_serve = min(Y, max_capacity)
        earnings = passengers_can_serve * Z
        results.append(str(earnings))
        
    print('\n'.join(results))

if __name__ == '__main__':
    main()