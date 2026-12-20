# Spice Level
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def main():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    results = []
    
    for i in range(1, T + 1):
        X = int(data[i])
        if X < 4:
            results.append("MILD")
        elif X < 7:
            results.append("MEDIUM")
        else:
            results.append("HOT")
            
    print('\n'.join(results))

if __name__ == '__main__':
    main()