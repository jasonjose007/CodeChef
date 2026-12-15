# Primality Test
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Number Theory, Primality Checking

import sys

def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    T = int(input_data[0])
    results = []
    for i in range(1, T + 1):
        N = int(input_data[i])
        if is_prime(N):
            results.append("yes")
        else:
            results.append("no")
    print('\n'.join(results))

if __name__ == '__main__':
    main()