def fibonacci(n):
    sequence = []
    a, b = 0, 1
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence

n = int(input("How many terms of Fibonacci sequence? "))
print("Fibonacci sequence:", fibonacci(n))
