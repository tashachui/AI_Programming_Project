def can_donate_blood(age, weight):
    if age >= 18 and weight >= 50:
        return "You can donate blood."
    else:
        return "You cannot donate blood."

# Example usage:
age = int(input("Enter your age: "))
weight = float(input("Enter your weight in kg: "))

result = can_donate_blood(age, weight)
print(result)
