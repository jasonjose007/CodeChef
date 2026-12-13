# Discount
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
    for i in range(1, T + 1):
        x = int(data[i])
        print(100 - x)

if __name__ == '__main__':
    main()