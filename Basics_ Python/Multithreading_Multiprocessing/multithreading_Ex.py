import time 
import threading


t = time.time()

even_arr = [i for i in range(1, 50) if i%2==0]
time.sleep(0.8)

odd_arr = [a for a in range(1, 100) if a%2==1 ]
time.sleep(0.8)

s_arr = [x for x in range(1, 100) if x%7==0]
time.sleep(0.8)

print(even_arr)
print(odd_arr)
print(s_arr)
print("Done in", time.time()-t)

import time
import threading

def process_arr(arr):
    print(arr)# This function will serve as the target for each thread
    time.sleep(0.8)

even_arr = [i for i in range(1, 50) if i%2==0]


odd_arr = [a for a in range(1, 100) if a%2==1 ]


s_arr = [x for x in range(1, 100) if x%7==0]



print(even_arr)
print(odd_arr)
print(s_arr)

t = time.time()

t1 = threading.Thread(target=process_arr, args=(even_arr,))
t2 = threading.Thread(target=process_arr, args=(odd_arr,))
t3 = threading.Thread(target=process_arr, args=(s_arr,))

t1.start()
t2.start()
t3.start()


t1.join
t2.join
t3.join


print("Done in", time.time()-t)
process_arr(f"There are {threading.active_count()} thread in this program")
