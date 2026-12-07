import numpy as np
#create one dimensional array
marks1=np.array([10,25,56,78,32])
print(marks1)

#create two dimensional array
marks2=np.array([[15,43,44,75,72],[45,35,86,98,12],[56,89,57,63,72],[78,85,96,88,82]])
print(marks2)

#understand the properties of an array
print(marks2.ndim)
print(marks2.shape)
print(marks2.size)
print(marks2.dtype)

#array function
print(np.zeros((3,3)))
print(np.ones((2,4)))
print(np.arange(1,11))
print(np.linspace(0,100,5))

#indexing and slicing
print(marks2[0]) #marks of first student
print(marks2[:,1]) #marks os second subject(2nd column)
print(marks2[1,2])#marks of second student's third subject
print(marks2[0:2,:])

#mathematical operations
print(marks2 + 5)
print(marks2 * 2)
print(marks2 - 10)
print(marks2 / 2)

#aggregation functions
print(marks2.sum())
print(marks2.mean())
print(marks2.min())
print(marks2.max())
print(marks2)

#axis operation
print(marks2.mean(axis=0)) #subject wise average
print(marks2.mean(axis=1)) #student-wise average

