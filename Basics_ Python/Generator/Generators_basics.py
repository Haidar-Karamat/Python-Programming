#---------------------Generator is a simple way to creating iterator--------------------------
def remote_control_next():
   yield 'POGO'
   yield 'CNN'
   yield 'BBC'
   yield 'SONY'


itr = remote_control_next()
print(itr)
for c in remote_control_next():
   print(c)

def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a+b

for i in fib():
    if i < 100:
        print(i)