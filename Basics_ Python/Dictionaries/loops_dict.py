elements = [
    {'name': 'mona', 'transaction_amount': 1000, 'device': 'iphone-10'},
    {'name':'dhaval','transaction_amount': 400, 'device': 'google pixel'},
    {'name': 'kathy', 'transaction_amount': 200, 'device': 'vivo'},
    {'name': 'aamir', 'transaction_amount': 800, 'device': 'iphone-8'}
]
for dict in elements:
    for keys in dict.keys():
        print(keys)
    
#for excercise in dsa

def printing_value_for_key(elements, keys=None):
        for element in elements:
             if keys in element:
                  print(f"The values of keys:{element[keys]}")
             else:
                  print(f"The value of element:{element}")

if __name__ == '__main__':
     elements = [
    {'name': 'mona', 'transaction_amount': 1000, 'device': 'iphone-10'},
    {'name':'dhaval','transaction_amount': 400, 'device': 'google pixel'},
    {'name': 'kathy', 'transaction_amount': 200, 'device': 'vivo'},
    {'name': 'aamir', 'transaction_amount': 800, 'device': 'iphone-8'}
]
     printing_value_for_key(elements, keys='transaction_amount')
     
     

