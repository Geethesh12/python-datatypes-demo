# Task 2: Variables, Data Types & Type Conversion
# Python Developer Internship

# 1. Declare variables of different data types
integer_var = 10              # int
float_var = 3.5              # float
string_var = "Python"        # string
boolean_var = True           # boolean

# 2. Print the type of each variable
print("Type of integer_var:", type(integer_var))
print("Type of float_var:", type(float_var))
print("Type of string_var:", type(string_var))
print("Type of boolean_var:", type(boolean_var))

print("-" * 40)

# 3. Perform arithmetic operations
sum_result = integer_var + float_var
product_result = integer_var * float_var

print("Sum:", sum_result)
print("Product:", product_result)

print("-" * 40)

# 4. Convert string input to int and float using type casting
user_input = input("Enter a number: ")

try:
    int_value = int(user_input)      # Convert string to int
    float_value = float(user_input)  # Convert string to float

    print("Integer value:", int_value)
    print("Float value:", float_value)

except ValueError:
    # 5. Handle invalid input
    print("Invalid input! Please enter a numeric value.")

print("-" * 40)

# 6. Concatenate strings and numbers properly
age = 21
message = "My age is " + str(age)   # Convert number to string
print(message)

print("-" * 40)

# 7. Demonstrate dynamic typing
data = 100
print("Data:", data, "| Type:", type(data))

data = "Now I am a string"
print("Data:", data, "| Type:", type(data))

data = 5.75
print("Data:", data, "| Type:", type(data))

# Python allows changing variable type at runtime (dynamic typing)