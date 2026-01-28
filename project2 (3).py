'''
Project 2 - Home Sales - Fall 2024  
Author: Tihnan Azfar Ahmed 

Describe the program here: The program analyses real estate sales from an input file and analyses each line of data from the input file and associates a sale value with each user in the input file. Using functions and mathematical operators the mean and maximum value of the sales are computed and displayed according to this program 

I have neither given or received unauthorized assistance on this assignment.
Signed: Tihnan Azfar Ahmed
'''

def read_data(filename):#function that reads the required input text file which is a string represnting the input file as the parameter an and appends values to the list called sales in accordance to the values of name and sales on the text file lines, the function returns the appended list which is a list of values representing one sale,
    sales = []
    with open(filename, 'r') as file:
        for line in file:
            parts = line.split()
            first_name = parts[1]
            last_name = parts[0]   
            price = int(parts[2])   
            sales.append([first_name, last_name, price])
    return sales

def compute_sum(sales):  #the function has parameter of list of sales and increments the value of variable total for each value in sales by iterating using a for loop, the function returns the value of total after iterating across the loop to, the function returns the value of total sum of all sales
    total = 0
    for sale in sales:
        total += sale[2]  
    return total

def compute_avg(sales): #the function takes a parameter of list of sales that is appended in the read_data function and assigns variable for total of sales and uses it to return average of all sales values. The function returns the value of average for all sales in the list 
    total = compute_sum(sales)
    average = total // len(sales)  
    return average

def get_largest_sale(sales): #the function takes a parameter of lists of sales that is appended in the read_data function and assigns value to variable largest for the largest value in the function. The function runs a for loop to iterate across the list of values and uses a conditional expression to determine the value in the list being iterated for which is the largest value in the list of values. The function returns the largest value in the list after evaluating the conditional expression
    largest = sales[0]
    for sale in sales:
        if sale[2] > largest[2]: 
            largest = sale
    return largest

def get_smallest_sale(sales): #the function takes a parameter of lists of sales that is appended in the read_data function and assigns value to variable smallest for the smallest value in the function. The function runs a for loop to iterate across the list of and uses a conditional expression to determine the value in the list being iterated for which is the smallest value in the list of values. The function returns the largest value in the list after evaluating the conditional expression
    smallest = sales[0]
    for sale in sales:
        if sale[2] < smallest[2]:  
            smallest = sale
    return smallest

def main(): #This is the main function in the program which reads the file name to process from the user and, with the assistance of other functions and produces output, the function in this case has no parameters and returns the required outputs
    print("Let's analyze those sales!\n")
    filename = input("Enter the name of the file to process? ")
    
    sales = read_data(filename)
    
    print("\nNumber of sales:", len(sales))
    total_sales = compute_sum(sales)
    print("\nTotal:", total_sales)
    average_sales = compute_avg(sales)
    print("\nAverage:", average_sales)
    
    largest_sale = get_largest_sale(sales)
    print("\nLargest sale:", largest_sale[1], largest_sale[0], largest_sale[2])
    
    smallest_sale = get_smallest_sale(sales)
    print("\nSmallest sale:", smallest_sale[1], smallest_sale[0], smallest_sale[2])
    
    print("\n\nNow go sell some more houses!")

if __name__ == '__main__':
    main()