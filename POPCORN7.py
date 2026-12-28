# Popcorn Buying
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def main():
    X = int(sys.stdin.readline())
    leftover = X - 100
    buckets = leftover // 50
    print(buckets)

if __name__ == '__main__':
    main()