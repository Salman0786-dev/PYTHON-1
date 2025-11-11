class PowerCalculator:
 def pow(self, x, n):
 
 # Handle base case when n is 0
 
   if n == 0:
    return 1
 
 # If power is negative, convert to positive and compute reciprocal
 
   if n < 0:
     return 1 / self.pow(x, -n)
 
 # Recursive power calculation
 
   if n % 2 == 0:
    half = self.pow(x, n // 2)
    return half * half
   else:
      return x * self.pow(x, n - 1)

# Create object of the class

calc = PowerCalculator()

# Input from user

base = float(input("Enter base (x): "))
exponent = int(input("Enter exponent (n): "))

# Call the pow function and print result

result = calc.pow(base, exponent)
print(f"{base}^{exponent} = {result}") 
