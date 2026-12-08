def fibonacci(n):
    fib_series = []
    a, b = 0, 1
    for _ in range(n):
        fib_series.append(a)
        a, b = b, a + b
    return fib_series

# Example usage:
if __name__ == '__main__':
    n = 10  # You can change this value to generate more or fewer numbers
    print(fibonacci(n))