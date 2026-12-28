# Highest Divisor
# Platform: CodeChef
# Difficulty: Easy
# Topics: Algorithms

import sys

def main():
    n = int(sys.stdin.readline().strip())
    ans = 1
    for i in range(10, 0, -1):
        if n % i == 0:
            ans = i
            break
    print(ans)

if __name__ == '__main__':
    main()