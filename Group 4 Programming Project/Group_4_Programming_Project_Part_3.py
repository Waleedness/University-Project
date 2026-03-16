import openpyxl as xl
from openpyxl import Workbook
#This is to import needed modules
counter = xl.load_workbook("counter.xlsx")
sheet = counter.active
#Opens the file counter and allows you to work through it

def cost(day,time):
    counts = sheet.cell(day+2,time+2).value
    if counts < 50:
        cost = 0.05
    elif counts < 100:
        cost = 0.07
    elif counts < 150:
        cost = 0.10
    elif counts < 300:
        cost = 0.20
    elif counts < 600:
        cost = 0.30
    elif counts < 1000:
        cost = 0.50
    elif counts >= 1000:
        cost = 0.8
    return cost
#This function would look through the excel file for the given day and time and would return the cost depending on the criteria 


order = xl.load_workbook("orders.xlsx")
customer = xl.load_workbook("customers.xlsx")
o_sheet = order.active
c_sheet = customer.active
# This bit opens the files "orders" and "customers" for use

while True:
    valid_numbers = [cell.value for cell in c_sheet["A"][1:c_sheet.max_row + 1]]
    try:
        customer_number = int(input("Enter customer number: "))
        if customer_number in valid_numbers:
            print("This is a valid customer number") 
            break
        else:
            print("This is not a valid customer number try again")
    except ValueError:
        print("This is not a integer try again")
#This subroutine asks for a customer number, then searches through the "customers" file and gives a response based on criteria
#The valid numbers goes through all customer numbers and stores them as the valid ones
#If you are to put in a non integer value you will also be sent to the start of the loop

column = xl.utils.column_index_from_string("A")
for r in range(1,c_sheet.max_row + 1):
    cell = c_sheet.cell(row=r, column=column)
    if cell.value == customer_number:
        i = r
        j = column
        break
#Goes through the collumn A in "customers" file to find what row the customer number is on
customer_name = c_sheet.cell(i,j+1).value
#Uses the information from the above subroutine to get the customer name

wb = Workbook()
invoice = wb.active     
invoice.title = "Data" 
#Opens a new workbook, titles the excel file "invoice" and titles the sheet "Data"

c = xl.utils.column_index_from_string("B")
#Saves what column we are going through
inputr = 5
inputc = 2
#row and column numbers
totalcost = 0
#Total cost should always be defined and begin at 0

for r in range(1,o_sheet.max_row + 1):
    cell = o_sheet.cell(row=r, column=c)
    #Seaches the cell in the row and column and stores it
    if cell.value == customer_number:
        # Gets the row and column number of the cell that contains the value we're looking for
        order_number = o_sheet.cell(r,c-1).value
        #Uses the row number and column to get order number value
        time = o_sheet.cell(r,c+2).value
        date =(o_sheet.cell(r,c+1).value).date()
        #As before used the row number and column number to get time and date
        #Use the .date function to convert the date to correct format
        rcost = cost(date.weekday(),time)
        #Uses the cost function from earlier to get the cost
        totalcost = totalcost + rcost
        #Since we want the total cost we go through every time we get the criterai and adds it to previous total cost
        invoice.cell(inputr,inputc).value = order_number
        invoice.cell(inputr,inputc+1).value = date
        invoice.cell(inputr,inputc+2).value = time
        invoice.cell(inputr,inputc+3).value = rcost
        #These 4 lines get the respective data using the row and columns from before and saves it as what is needed
        inputr += 1
        #Add 1 to the r so it moves down a row

balance = c_sheet.cell(i,j+3).value
#Using row and column from the first column search that took place, it gets the current balance of the customer

invoice["A1"] = "Invoice for " + str(customer_name)
invoice["B1"] = "Customer number: " + str(customer_number)
invoice["B3"] = "Order number"
invoice["C3"] = "Date"
invoice["D3"] = "Time"
invoice["E3"] = "Cost"
invoice["H3"] = "Total cost: "
invoice["I3"] = totalcost
invoice["H4"] = "Balance: "
invoice["I4"] = balance
#Theses lines fill in the cells with the given information 

newbalance = balance - totalcost
#Calculates new balance for customer

if balance > totalcost:
    invoice["H5"] = "New balance: "
    invoice["I5"] = newbalance
    #If balance is more than total cost it will write down the new balance
else:
    from Group_4_Programming_Project_Part_2 import modpower
    invoice["H5"] = "New balance: "
    invoice["I5"] = 0
    invoice["H6"] = "Amount Due: "
    invoice["I6"] = abs(newbalance)
    invoice["H7"] = "Charged to: "
    y = c_sheet.cell(i,j+2).value
    #y is encrypted card details
    invoice["I7"] = modpower(y, c_sheet["H3"].value, c_sheet["H2"].value)
    #If the balance is less than or equal to total it will print new balance as 0
    #It will then take the absolute value of new balance and write it down as amount charged
    #Lastly it will take use the modpower function from part 2 and use it to decrypt card details
    #And write down what card was charged

invoice.column_dimensions["A"].width=30
invoice.column_dimensions["B"].width=30
invoice.column_dimensions["C"].width=15
invoice.column_dimensions["H"].width=15
invoice.column_dimensions["I"].width=15
#This extends the column widths 

wb.save("invoice.xlsx")
#Saves excel file as invoice