fruit = 'Apple'
print('peanut' in fruit)
print('cherry' not in fruit)
print(fruit== 'Apple')
print(fruit== 'Banana')
print(fruit!= 'Grapes')


car = 'BMW'
print(car.lower() == 'bmw')

Company = 'vi'
print(Company.upper() == 'VI')

Grade = 98
print(Grade > 50)
print(Grade < 90)
print(Grade <= 98)
print(Grade >= 100)

item_list = ['banana', 'apple', 'watch', 'knife', 'butter']
print('peanut' in item_list)
print('banana' in item_list)
print('nutela'  not in item_list)
print('apple' not in item_list)

print('banana' and 'knife' in item_list)

gues_number = 234
if gues_number >= 100 and gues_number < 500:
    print('your gues is correct ', gues_number)
else :
    print('your guese is wrong')    


gues_number = 90
print(gues_number < 50 or gues_number > 80 )