# Apples and Oranges
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def main():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    X = int(data[0])
    A = int(data[1])
    B = int(data[2])
    
    if X >= A + B:
        print("Yes")
    else:
        print("No")

if __name__ == '__main__':
    main()