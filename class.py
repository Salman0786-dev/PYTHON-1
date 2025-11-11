# Define a class

class StringReverser:
 def init(self, input_string):
  self.input_string = input_string
 def reverse_words(self):
  words = self.input_string.split()
  reversed_words = words[::-1]
  return ' '.join(reversed_words)

#   Get input from user

user_input = input("Enter a string: ")


#  Create object of the class and call the method

reverser = StringReverser(user_input)
result = reverser.reverse_words()
print("Reversed string word by word:", result) 