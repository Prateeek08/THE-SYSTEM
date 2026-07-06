import pandas as pd
import csv
from datetime import date
#---------------------------------1st question

question_1 = input("You did coding today?(yes/no) : ").lower()
point_1st = 5  
point_2nd = -5 
point_3rd = 0 
if question_1 =="yes": 
     point_1 = point_1st 
elif question_1=="no":  
     point_1 = point_2nd
elif question_1 =="":
     point_1 = point_3rd
     
#---------------------------------2nd question

question_2 = input("You did studies today?(yes/no) : ").lower()
point_1st = 5  
point_2nd = -5 
point_3rd = 0 
if question_2 =="yes": 
     point_2 = point_1st
elif question_2=="no":  
    point_2 = point_2nd 
elif question_2 =="":
     point_2 = point_3rd
     
#---------------------------------3rd question

question_3 = input("You did exercise today?(yes/no) : ").lower()
point_1st = 5  
point_2nd = -5 
point_3rd = 0 
if question_3 =="yes": 
     point_3 = point_1st 
elif question_3=="no":  
    point_3 = point_2nd
elif question_3 =="":
     point_3 = point_3rd

#---------------------------------print 

print(f"points for coding :{point_1}")
print(f"points for study :{point_2}")
print(f"points for exercise :{point_3}")
Daily_point = (point_1+point_2+point_3)
print(f"Total Points :{Daily_point}")
#---------------------------------date
total_point = (f"code: {point_1}, studies: {point_2}, exercise: {point_3}")
today = date.today()
#---------------------------------csv

with open ("task.csv","a", newline="") as file:
     writer = csv.writer(file)
     writer.writerow([today,total_point,Daily_point])


