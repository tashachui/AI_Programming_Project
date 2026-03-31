def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Test the function
value = 42
result = check_even_odd(value)
print(f"The number {value} is {result}.")
