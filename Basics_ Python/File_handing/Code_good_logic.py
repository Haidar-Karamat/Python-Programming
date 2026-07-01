import csv
from pathlib import Path
try:
    path = Path("C:\\Python_programming\\Algorithm\\nyc_weather.csv")
    #print(path.read_text())
except FileNotFoundError:
    print("File is not found,Please check path again!")
except Exception as e:
    print(f"An error occured: {e}")

wheather_dict = {}

with path.open() as csvfile:
    reader = csv.reader(csvfile)
    next(reader)#Skip the header row
    for date, temp in reader:
        wheather_dict[date] = int(temp)

print(wheather_dict)

Concept for add/sum(other operation)  [values] in dict
total_sum = 0
for i, (date, temp) in enumerate(wheather_dict.items()):
   if i < 7:
       total_sum += temp
   else:
       break
avg_week_one = total_sum//i
print(f"Avg temp in first week:-{avg_week_one}")
max_temp_value = max(wheather_dict.values())
print(f"Maximum temp in 10 days is:-{max_temp_value}")

#base method
max_temp_date = None
max_temp_value = float('-inf')#initialize to a very low value

for date, temp in wheather_dict.items():
    if temp > max_temp_value:
        max_temp_value = temp
        max_temp_date = date

print(f"Maximum Temp of days record in date {max_temp_date} is {max_temp_value}F")