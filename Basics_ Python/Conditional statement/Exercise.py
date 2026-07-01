alien_color = ['green', 'yellow', 'red']
if 'green' in alien_color :
    print('Player just earn five point')
elif 'yellow' in alien_color:
    print('marzi hai')
else :
    None        


alien_color = ['green', 'yellow', 'red']
if 'green' in alien_color :
    print('Player just earn five point') 
else :
    print('player just earn ten points')    


alien_color = ['green', 'yellow', 'red']
if 'green' in alien_color :
    print('Player just earn 5 point')
elif 'yellow' in alien_color:
    print('Player just earn 10 point')
elif 'red' in alien_color:
    print('Player just earn 15 point') 
else :
    print('player just earn ten points')                   

#if you want to print each line of code
alien_color = ['green', 'yellow', 'red']
if 'green' in alien_color :
    print('Player just earn 5 point')
if 'yellow' in alien_color:
    print('Player just earn 10 point')
if 'red' in alien_color:
    print('Player just earn 15 point') 
else :
    print('player just earn ten points')                       


def factorial_num(n=None) :
    if n==0:
        return 1
    else :
        return n * factorial_num(n-1)


print(factorial_num(5))        