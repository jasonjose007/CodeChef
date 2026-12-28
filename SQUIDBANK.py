# Squid Game - Piggy Bank
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def main():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    N = int(data[0])
    K = int(data[1])
    
    eliminated = N - K
    prize_pool = eliminated * 10000
    print(prize_pool)

if __name__ == '__main__':
    main()