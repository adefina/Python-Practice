#this program asks for the name of a file and displays the 
#first 5 lines of the file's content 

#create main function
def main():
   #store input from user for file name in file1 variable
   file1 = input('Enter the name of a file to view the first five lines: ')
   #infile as file object to open file1 in read mode 
   infile = open(file1,'r')

   #store first line of file in line1 variable
   line1 = infile.readline()
   #store second line of file in line2 variable
   line2 = infile.readline()
   #store third line of file in line3 variable 
   line3 = infile.readline()
   #store fourth line of file in line4 variable 
   line4 = infile.readline()
   #store fifth line of file in line5 variable 
   line5 = infile.readline()

   #close the file 
   infile.close()
   #display line1/first line of file
   print(line1)
   #display line2/second line of file 
   print(line2)
   #display line3/third line of file 
   print(line3)
   #display line4/fourth line of file 
   print(line4)
   #display line5/fifth line of file
   print(line5)

#call main function to execute 
main()
