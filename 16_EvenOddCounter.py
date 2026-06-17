#This program generates 100 random numbers and tells the user how many of the
#random numbers selected were odd and even.

import random

MAX = 100

def counter():
   evenCounter = 0
   oddCounter = 0
   totalNumber = 0
   for total in range(MAX):
      number1 = random.randint(0,1000)
      even = isItEven(number1)
      
      if even == 'Even':
         evenCounter += 1
      else:
         oddCounter += 1
         
      totalNumber += 1
   print(f"Of the total {totalNumber} numbers selected, {oddCounter} were odd and {evenCounter} were even.")

def isItEven(num):
   if (num % 2) == 0:
      result = 'Even'
      return result
   else:
      result = 'Odd'
      return result
	

counter()
