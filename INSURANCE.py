# Insurance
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
    results = []
    
    for i in range(1, 2 * T + 1, 2):
        X = int(data[i])
        Y = int(data[i+1])
        if Y <= X:
            results.append(str(Y))
        else:
            results.append(str(X))
            
    print('\n'.join(results))

if __name__ == '__main__':
    main()