 
# Importing string module

import string
 
# Function to check if a string is a pangram

def is_pangram(s):
 s = s.lower()
 for char in string.ascii_lowercase:
  if char not in s:
    return False
 return True
 
# Input from user

input_str = input("Enter a string: ")
 
# Check and display result

if is_pangram(input_str):
 print("The string is a Pangram.")
else:
 print("The string is NOT a Pangram.") 
