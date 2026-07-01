#Ques1-
interger = [0, 1, 2, 3, 4]
binary = ["0", "1", "10", "11", "100"]

comb_dict = {integer:binary for integer, binary in zip(interger, binary)}
print(comb_dict)



#Ques2-
num_list = [12, -9, -7, 89, 0, -34]
ad_inverse_list = [-i for i in num_list ]
print(ad_inverse_list)


#Ques3-
num = [3, -3, 1, 2, -2]
square_dict = {i*i for i in num}
print(square_dict)