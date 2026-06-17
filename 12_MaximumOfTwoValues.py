#This program accepts two integer values from the user and returns the value of the two that is greatest

#create the main function for gathering numbers and displaying result
def main():
   #input from user for the first number to compare
   num1 = int(input('Enter a number: '))
   #input from user for the next number to compare
   num2 = int(input('Enter another number: '))
   #storing the result of the max function to larger variable 
   larger = max(num1,num2)
   #display the larger number of the two numbers provided
   print(f'The larger number is {larger}.')

#the max function to determine which number provided is larger
def max(num1,num2):
   #if num1 is larger than num2
   if num1 > num2: 
      #return num1 to larger variable above if it is larger of the two 
      return num1
   #otherwise if num2 is larger than num1
   elif num2 > num1:
      #return num2 to larger variable above if it is larger of the two 
      return num2
   #and if neither of those conditions exist for provided numbers
   else:
      #Display that the values are equal and larger number message will also display none
      print('Both values are equal.')

#call the main function to execute
main()
