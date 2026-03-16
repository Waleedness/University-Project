import numpy as np
import pandas as pd
import datetime as dt
import seaborn as sns
from matplotlib import pyplot as plt
#This here is just all the Libraries used 

array = np.full((7,24),0, dtype = int)
#Creates a 7 by 24 array and fills it with zero
#print(array)

date_index = pd.Index(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
testframe = pd.DataFrame(array, index = date_index)
#Creates a index for the weekdays and makes a Dataframe with Weekdays for rows and hours for from 0 - 23 for collumns
#print(testframe)

orders = pd.read_excel("orders.xlsx")
#This reads the excel file orders and saves it as orders
#This part could have been done in 2 different ways
#One way was to save orders file in same folder as the code and write it like this
#Other way was to save it anywhere and write the path needed to get to the folder
#print(orders)
        
for i, row in orders.iterrows():
    while i < 50000:
        date = dt.datetime.date(row["Day of show"]).weekday()
        day = date_index[date]
        time = row["Time of show"]
        testframe.at[day,time] = testframe.at[day,time] + 1
        break
#This for loop would go through all the rows for date and day it would get the date and day
#Then it would convert the date to a number so 0 being Monday all the way up to 6 being Sunday
#Then I would take this number as use the index to get the day of the week
#Using time and day I could use this to find what entry in the testframe I would like to add a 1 to 
#Then I would add 1 to previous value of that testframe
#print(testframe)

filename = "counter.xlsx"
testframe.to_excel("counter.xlsx")
#This would save the testframe as a excel file

data = pd.read_excel("counter.xlsx", index_col=0)
fig, ax = plt.subplots(figsize=(20, 15))
sns.heatmap(data, annot = True, annot_kws = {"fontsize" : 10,"fontweight" : "bold"}, fmt = "g", linewidths= 1)
plt.savefig("Heatmap.png")
plt.show()
#This part creates the Heatmap
#fig, ax makes the heatmap the size you want
#All of the bit in sns.heatmap was all preference so what fontsize or fontstyle I wanted
import openpyxl as xl
counter=xl.load_workbook('counter.xlsx')

