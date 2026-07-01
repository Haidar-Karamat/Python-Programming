#Multithreading is a technique where multiple threads run concurrently within a single process. 
# It’s useful for I/O-bound tasks like web scraping or file operations where waiting times can be significant


#key component
#Thread: The smallest unit of a process that can be scheduled and executed.
#GIL (Global Interpreter Lock): Python has a GIL, which prevents multiple native threads from executing Python bytecodes simultaneously. 
# This means true parallelism is limited, but it can still be very beneficial for I/O-bound tasks

#Important Points to Consider:
#Thread Creation: Use threading.Thread to create a new thread, passing the target function and arguments
#Starting Threads: Use start() method to start a thread.
#Joining Threads: Use join() method to wait for threads to complete.



#Why Use Multithreading
#Speed Up Tasks: It's useful for tasks that involve waiting, like downloading files or reading data
#Efficient Use of Resources: Helps make the best use of your computer’s resources
import time
import threading

def square_numbers(number):
    print("Square of numbers:-")
    for n in number:
        time.sleep(0.2)
        print("Square:-", n*n)

def cube_number(number):
    print("Cube of numbers:-") 
    for n in number:
        time.sleep(0.2)
        print("Cube:-", n*n*n)

arr = [2, 3, 4, 5, 6]

t = time.time()
print(square_numbers(arr))
print(cube_number(arr))
print("done it", time.time()-t)


#By multithreading

print("\n Using multithreading")
import time
import threading

def square_numbers(number):
    print("Square of numbers:-")
    for n in number:
        time.sleep(0.2)
        print("Square:-", n*n)

def cube_number(number):
    print("Cube of numbers:-") 
    for n in number:
        time.sleep(0.2)
        print("Cube:-", n*n*n)

arr = [2, 3, 4, 5, 6]

t = time.time()


#Thread Creation: Use threading.Thread to create a new thread, passing the target function and arguments
t1 = threading.Thread(target=square_numbers, args=(arr,))
t2 = threading.Thread(target=cube_number, args=(arr,))


#Starting Threads: Use start() method to start a thread
t1.start()
t2.start()


#Joining Threads: Use join() method to wait for threads to complete
t1.join()
t2.join()

print('Done in:', time.time()-t)