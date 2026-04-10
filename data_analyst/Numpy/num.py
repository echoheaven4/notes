import numpy as np

#print(np.__version__) # print the version of numpy
 
#arrau = np.array([1,5,9,7]) # create a numpy array

#arrau = 2*arrau

#print(arrau)

#multidimensional array and array access of elements

"""array = np.array([
    [ 'A', 'V', 'D'], 
    ['K' , 'I', 'M'],
    ['J','Y', 'L']
    ])

name = array[0,1] + array[1,1] +array[2,0] +array[0,0] + array[2,1]

print(name)
#print(array.ndim)
#print(array.shape)"""


#slicing

"""array = np.array([
    [1,2,3,11],
    [4,5,6,12],
    [7,8,9,13]
])

#print(array.ndim)
#print(array.shape)

print(array[::,0:1:2])"""

#scaler arithmetic

array = np.array([1,5,9])

print(array-1)
print(array+2)
print(array*3)
print(array/4)