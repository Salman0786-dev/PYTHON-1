def isPrimeNumber(num):
 isPrime = 1
 for i in range(2, num):
    if (num % i == 0):
     isPrime = 0
     break
     if (isPrime==1 or num==2):
      return 1
    else:
     return 0
rows=int(input("Enter the number of rows"))
counter = 2
for i in range(1,rows+1):
 for j in range(1,i+1):
  while(not isPrimeNumber(counter)):
   counter=counter+1
print(counter, end=" ")
counter=counter+1
print(" ") 