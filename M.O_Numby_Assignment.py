import numpy as np

def Matrix_Addition( a , b ):
    c = np.add(a,b) 
    return c

def Matrix_Multiplication( a , b ):
    c = np.dot(a,b) # or c = np.matmul(a,b) or c = a @ b
    return c

def Determinant_Calculation( a ):
    c = np.linalg.det(a)
    return c

def Matrix_Inverse( a ):
    c = np.linalg.inv(a)
    return c

def Linear_Systems( a , b ):
    c = np.linalg.solve(a,b) 
    return c

x = np.array([[23.4],[54.23],[42.3],[34.63]])
y = np.array([[64.27],[75.72],[93],[86.66]])

print('Addition:\n' , Matrix_Addition(x,y))

x = np.array([[23.4, 54.23],[42.3, 34.63]])
y = np.array([[64.27, 75.72],[93, 86.66]])

print('\nMultiplication:\n' , Matrix_Multiplication(x,y))

x = np.array([[42,75,85],
              [53,34,78],
              [64,55,23]])

print('\nDeterminant:\n' , Determinant_Calculation(x))

print('\nInverse:\n' , Matrix_Inverse(x))


x = np.array([[4, 7],
              [2, 6]])

y = np.array([[1, 2],
              [3, 4]])

z = np.array([25, 18])

print('\nSolution to equation:\n' , Linear_Systems(x,y))
