#This is a simple python program which will allow users to demonstrate a very simple percolation process.
#It takes dimensions from user the and according to those dimensions a dynamic grid with 2 digit random numbers and random slots will be created.
#If there is empty slots in the column,percolation is not possible.
#In last row it will state whether the percolation is possible or not.
#The output will be saved to a text file and a HTML file.
#This program is designed to run on command prompt.


import sys
import random
from datetime import datetime


rows = 0
columns = 0
grid = []
multiplier = []


#Functions


#Saving the data to a html file to display in the browser


def htmlFile():
    time = datetime.now().strftime("%Y_%m_%d")
    ranNum = random.randint(1000, 9999)
    fileName = f"{time}_{ranNum}.html"
    with open(fileName, 'w') as html:
        html.write("<!DOCTYPE html>\n")
        html.write("<html>\n")
        html.write("<head>\n")
        html.write("<title>html.html</title>\n")
        html.write("<style>\n")
        html.write("table, th, td { border: 1px solid black; border-collapse: collapse; padding: 5px; }\n")
        html.write("td { font-weight: bold; }\n")  # Making all the values bold
        html.write("</style>\n")
        html.write("</head>\n")
        html.write("<body>\n")       
        html.write("<table>\n")
        for row in grid: #writing output to the table
            html.write("<tr>\n")
            for value in row:
                html.write(f"<td>{value if value is not None else ''}</td>\n")
            html.write("</tr>\n")
        html.write("</table>\n")
        html.write("</body>\n")
        html.write("</html>\n")


#Saving the data to a text file         


def textFile(): 
    time = datetime.now().strftime("%Y_%m_%d")
    ranNum = random.randint(1000,9999)
    fileName = f"{time}_{ranNum}.txt"
    with open(fileName,'w') as file:
     for row in grid:       
         file.write("   ".join([str(value) if value is not None else '  ' for value in row]))
         file.write('\n')


#If there are no dimensions passed by the user.

  
def NoDimensions():
    rows = 5
    columns = 5
    for _ in range(rows):
        row = []        
        for i in range(columns):
            nullColumn = random.choice([True,False]) #Randomly decides whether to have null value in the row or not.
            nullIndex = random.randint(0,columns-1)
            if nullColumn and i == nullIndex: #If the random decision is to have a null value
                row.append(None)
            else:
                row.append(str(random.randint(10,99)))                       
        grid.append(row)
    percStatus = []
    for p in range(columns):
        if any(row[p] is None for row in grid):
            percStatus.append('NO')
        else:
            percStatus.append('OK')
    grid.append(percStatus)  
    for row in grid:
        print('\n', "    ".join([str(value) if value is not None else '  ' for value in row]))


#If dimensions are passed by the user

        
def forDimensions():
   for _ in range(rows):
       row = []
       for i in range(columns):          
           nullColumn = random.choice([True,False])
           nullIndex = random.randint(0,columns-1)    
           if nullColumn and i == nullIndex:
               row.append(None)
           else:
               row.append(str(random.randint(10,99)))                    
       grid.append(row)
   percStatus = []
   for p in range(columns):
       if any(row[p] is None for row in grid):
           percStatus.append('NO')
       else:               
           percStatus.append('OK')
   grid.append(percStatus)  
   for row in grid:          
       print('\n', "    ".join([str(value) if value is not None else '  ' for value in row]))
             

#Main Program
                       
                
if len(sys.argv) <2:
    NoDimensions()
    textFile()
    htmlFile()
elif len(sys.argv) == 2:
    multiplier = sys.argv[1].split('x')   
    rows = int(multiplier[0])
    columns = int(multiplier[1])
#If user enters more than highest number or lower than lowest number.
    if rows < 3 or rows > 9 or columns < 3 or columns > 9:
               print('Error : Dimensions must be between 3x3 and 9x9')
    else:     
         forDimensions()
         textFile()
         htmlFile()
    
        

    



