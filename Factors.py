def isPrime(n):
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True
def primeFactorization(n):
    f, i = [], 2
    if isPrime(n): return [(n, 1)]
    while i * i <= n:
        c = 0
        while n % i == 0:
            n //= i; c += 1
        if c: f.append((i, c))
        if n > 1 and isPrime(n):
            f.append((n, 1)); break
        i += 1
    return f
def number_of_factors(f): 
    r = 1
    for _, p in f: r *= (p + 1)
    return r
def sum_of_factors(f):
    r = 1
    for p, e in f:
        r *= (p**(e + 1) - 1) // (p - 1)
    return r
num = int(input())
f = primeFactorization(num)
print("Prime Factorization:", f)
print("Number of factors:", number_of_factors(f))
print("Sum of factors:", sum_of_factors(f))
print("Product of factors:", num ** (number_of_factors(f) // 2))