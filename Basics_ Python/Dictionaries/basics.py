#Representation
Dictionary = {'mazhab':'islam','nabi':'Prophet Muhammad', 'title': 'Sallallahu Alaihi Wasallam', 'name':'haidar'}
#key===>denote===>mazhab, nabi,title, name
#value===>denote===>islam,Prophet Muhammad,Sallallahu Alaihi Wasallam,haidar

#Implementation
car_dict = {'color':'black', 'price': 100000}
print(car_dict['color'])
print(car_dict['price'])
new_color = car_dict['color']
print(f"Color of my new car is {new_color}")

#Adding new key-value
car_dict = {'color':'black', 'price': 100000}
car_dict['type'] = 'armed suv'
car_dict['height_cm'] = 290
print(car_dict)

#MOdifying the values
car_dict = {'color':'black', 'price': 100000}
car_dict['color'] = 'brown'
car_dict['price'] = 150000
print(car_dict)

#code related to dict
part_location = {'x_position': 0, 'y_position': 21, 'speed': 'high'}
print(f"Original position of particle_x:{part_location['x_position']}")

if part_location['speed'] == 'low':
    x_increment = 40
elif part_location['speed'] == 'medium':
    x_increment = 60
else:
    x_increment = 120

part_location['x_position'] = part_location['x_position'] + x_increment

print(f"New location of particle_x:{part_location['x_position']}")


#Removing key value pair (use del function)
car_dict = {'color':'black', 'price': 100000}
del car_dict['color']
print(car_dict)
