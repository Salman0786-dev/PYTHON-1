
# Read the file and extract unique words
def print_unique_words(filename):
    try: 
     with open(filename, 'r') as file:
      text = file.read().lower()
      words = text.split()
      unique_words = sorted(set(words))
      print("Unique words in alphabetical order:")
      for word in unique_words:
       print(word)
    except FileNotFoundError:
     print("File not found. Please check the filename and path.")

# Input filename from user

filename = input("Enter the filename (with .txt extension): ")
print_unique_words(filename)

# Input File:

# Hello world. This is a test file. Hello Python world! 
