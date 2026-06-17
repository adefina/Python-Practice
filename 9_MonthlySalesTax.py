#This program asks for the total sales for the month and calculates state, county, and total tax of the monthly sales 

#Set the global constants for state 
STATE_SALES_TAX = 0.05
#Set the global constant for county 
COUNTY_SALES_TAX = 0.025

#define function
def main(): 
   #create storage for total sales input from user
   total_sales = float(input('Enter the total sales for the month: '))
   #create storage for state tax calculation
   state_tax = float(total_sales * STATE_SALES_TAX)
   #create storage for county tax calculation
   county_tax = float(total_sales * COUNTY_SALES_TAX)
   #create storage for total tax collection 
   total_tax = float(state_tax + county_tax)

   #show the value of the state tax 
   print('The total state tax of the total monthly sales is $',
      #display formatted state tax to 2 decimal points, comma-separated
      format(state_tax,',.2f'))
   #show the value of the county tax 
   print('The total county tax of the total monthly sales is $', 
      #display formatted county tax to 2 decimal points, comma-separated
      format(county_tax,',.2f'))
   #show the total tax value 
   print('The total tax collected from your monthly sales of $',
      #format the total displayed sales for 2 decimal points, comma-separated
      format(total_sales,',.2f'),
      #continue statement to display to user
      'is $', 
      #format the total tax displayed for 2 decimal points, comma-separated
      format(total_tax,',.2f'),'.')

#call main function
main()
