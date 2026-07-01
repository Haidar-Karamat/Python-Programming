import time
import multiprocessing



def square_num(numbers):
    num_list = []
    for number in numbers:
        time.sleep(2)
        num_list.append(number*number)
    return num_list



def cube_num(numbers):
    num_list = []
    for number in numbers:
        time.sleep(2)
        num_list.append(number*number*number)
    return num_list



if __name__ == '__main__':
    arr = [i for i in range(1, 50)]
    print(f"Square: {square_num(arr)}")
    print(f"Cube: {cube_num(arr)}")
    p1 = multiprocessing.Process(target=square_num, args=(arr,))
    p2 = multiprocessing.Process(target=cube_num, args=(arr,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()
    print('All done!')
