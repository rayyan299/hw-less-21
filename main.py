# Function 1: Multiply directly (1 iteration)
def multiply_direct(n, m):
    return n * m

# Function 2: Multiply using N iterations (repeated addition)
def multiply_iterative(n, m):
    result = 0
    for _ in range(m):   # Add 'n' to result m times
        result += n
    return result

# Taking inputs from user
n = int(input("Enter N: "))
m = int(input("Enter M: "))

# Using both functions
print("Direct multiplication result:", multiply_direct(n, m))
print("Iterative multiplication result:", multiply_iterative(n, m))
