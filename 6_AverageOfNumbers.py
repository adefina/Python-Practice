#This program calculates the average of all numbers stored in a file
#using a for loop to iterate through the list of numbers in the file

#create the main function
def main():
   #create object that opens the file ex6-6.txt in read mode
   infile = open('ex6-6.txt','r')
   #set the initial accumulator total variable to zero 
   total = 0
   #set the initial accumulator count variable to zero
   count = 0
   #iterate for each line in the file 
   for line in infile:
      #store the line as an integer in variable num1
      num1 = int(line)
      #add the number to the total accumulator variable
      total += num1
      #add one to the count accumulator variable to track how many numbers
      count += 1
   #calculate the average from the final total and count of numbers 
   average = total/count
   #display the average of all numbers to two decimal places 
   print(f'The average of all numbers is {average:.2f}')
   #close the file 
   infile.close()

#call the main function to execute 
main()
