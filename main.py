# main.py
# Simple Python project to practice Codex

def greet_user(name):
    """Function to greet a user"""
    return f"Hello, {name}! Welcome to Codex practice."

def calculate_factorial(n):
    """Calculate factorial of a number"""
    if n < 0:
        return "Invalid input"
    factorial = 1
    for i in range(1, n+1):
        factorial *= i
    return factorial

def main():
    print(greet_user("Pat"))
    
    # Ask user for a number
    num = 5  # You can change this number to test
    print(f"Factorial of {num} is {calculate_factorial(num)}")
    
    # List numbers and check even/odd
    for i in range(1, 6):
        if i % 2 == 0:
            print(f"{i} is even")
        else:
            print(f"{i} is odd")

if __name__ == "__main__":
    main()
