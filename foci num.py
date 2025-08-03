def fibonacci_series(n):
    a, b = 0, 1
    print("Fibonacci series:")
    for _ in range(n):
        print(a, end=' ')
        a, b = b, a + b

# Input from user
terms = int(input("Enter the number of terms: "))

# Check for valid input
if terms <= 0:
    print("Please enter a positive integer.")
else:
    fibonacci_series(terms)