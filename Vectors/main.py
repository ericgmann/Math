import vectorfunctions as vf
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

v1 = vf.vector_creation("A")
v2 = vf.vector_creation("B")


print("A * B = ", vf.dot_product(v1, v2))
print("A * B = ", vf.dot_product_vector(v1, v2))
print("A x B = ", vf.cross_product(v1, v2))
print("A x B = ", vf.cross_product_vector(v1, v2))

print("angle = ", vf.vector_angle(v1, v2))

points = [v1, (0,0,0), v2]

x = [p[0] for p in points]
y = [p[1] for p in points]
z = [p[2] for p in points]

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(x, y, z, marker='o')  # connects points
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

plt.show()
