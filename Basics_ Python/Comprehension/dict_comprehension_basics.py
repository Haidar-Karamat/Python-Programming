cities = ["Delhi", "Riyadh", "Moscow", "Tehran"]
countries = ["India", "Saudi Arabia", "Russia", "Iran"]

#Zip funct:-Combine two or more list
z = zip(cities, countries)
print(z)
for pair in z:
    print(pair)

#dict comprehension:- Transform one dict into another dict
d = {city:country for city, country in zip(cities, countries) } 
print(d)