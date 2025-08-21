
temperatues = [32.5, 31.8, 33.0, 35.2, 36.61 ]


# to get average

total = 0

for i in temperatues:
    total += i
    
    
# getting average
average = total/len(temperatues)    
print("Average temperature is: ", average)




import numpy as np

# filled arrrays with 0s only
arrs = np.zeros(3)
print(arrs)


mat = np.zeros((3,3))
print(mat)

# filled arrrays with 1s only
arrs_one = np.ones(3)
print(arrs_one)


mat_one = np.ones((2,2))
print(mat_one)


# filled arrrays with specific number only

filled_arrs = np.full(3, 2)
print(filled_arrs)


filled_mat = np.full((2,2), 7)
print(filled_mat)


# to get sequence of numbers in array
list = np.arange(7)
print(list)

# [0 1 2 3 4 5 6]

list = np.arange(3, 9).reshape(3,2)
print(list)



# 
# [[3 4]
#  [5 6]
#  [7 8]]


list = np.arange(2,10, 2)   # start, stop, steps
print(list)

# [2 4 6 8]
