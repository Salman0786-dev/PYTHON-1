# Step 1: Create a module file named mymodule.py

def greet(name):
 return f"Hello, {name}! Welcome to Python Modules."

# Step 2: Create a main program file named main.py
# (importing and using the function from the module)

 from mymodule import greet
user_name = input("Enter your name: ")
message = greet(user_name)
print(message) 
