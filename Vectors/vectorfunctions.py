import math
import numpy as np

# Vector < a, b, c >
def vector_creation(name):
    points = list(map(int, input("Enter the elements (a, b, c): ").split(",")))
    print("vector", name, "created")
    return points

# A * B vector dot-product
def dot_product(vector1, vector2):
    vector = []
    for i in range(len(vector1)):
        vector.append(vector1[i] * vector2[i])
    sum = 0
    for i in range(len(vector)):
        sum += vector[i]
    return(sum)

# A * B vector dot-product in vector form
def dot_product_vector(vector1, vector2):
    vector = []
    for i in range(len(vector1)):
        vector.append(vector1[i] * vector2[i])
    return vector

# | A | magnitude of the vector
def magnitude(vector):
    total = 0
    for x in vector:
        total += x ** 2
    return total

# Angle between 2 vectors
def vector_angle(vector1, vector2):
    angle = 0
    sums = (dot_product(vector1, vector2)) / ((magnitude(vector1)) * (magnitude(vector2)))
    angle = math.acos(sums)
    return math.degrees(angle)

# A x B vector cross-product vector
def cross_product_vector(vector1, vector2):
    v1 = vector1
    v2 = vector2

    i = (v1[1]*v2[2]) - (v1[2]*v2[1])
    j = (v1[2]*v2[0]) - (v1[0]*v2[2])
    k = (v1[0]*v2[1]) - (v1[1]*v2[0])

    vector = [i,j,k]
    return vector

# A x B vector cross-producr
def cross_product(v1,v2):
    vector = cross_product_vector(v1,v2)
    total = 0
    for x in range(len(vector)):
        total += vector[x]
    return total


def determinant(A, B, C):
    matrix = [A, B, C]
    print(matrix)

A = [1, 2, 3]
B = [4, 5, 6]
C = [7, 8, 9]

determinant(A, B, C)


A = np.array([
    A, B, C

])

print(A)
print(A.shape)   # (2, 3)
print(A[0, 1])   # 2