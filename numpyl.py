from numpy import *
import numpy as np

# ================================================ basic functions =========================================
# a = sin(30 * pi / 180)
# b = cos(30)
# v = tan(30)

# print(a, b, v)

# x = mod(20, 3)
# print(x)

# a = [[1, 2, 3], [4, 5, 7], [8, 34, 34]]
# b = array(a)
# print(a)
# print(b)

# a = array([range (i, i + 3) for i in [2, 4, 6]])
# print(a)

# a = array([('x',3,5.2),('y',4,6.2)], dtype=[('name','U1'),('age','i4'),('weight','f4')])
# print(a)
# print(a['name'])
# print(a['age'])
# print(a['weight'])

# a = empty((3,4), dtype=int)
# print(a)

# ================================================ randoms =========================================
# a = random.uniform(1, 10)
# b = random.uniform(1, 10, (3,4))
# print(a)
# print(b)

# a = random.random((3,4)) / 10
# print(a)

# a = random.normal(0, 1, 10)
# print(a)

# a = random.randint(100, 150, size=5)
# print(a)

# b = random.randint(20, 150, size=(3,4))
# print(b)
# ================================================ rand and reshape and shuffle =========================================
# c = reshape(b, (6,2))
# print(c)

# a = random.rand(4,4)
# print(a)
# print("After shuffling:")

# random.shuffle(a)
# print(a)
# ================================================ copy =========================================
# a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# b = a.copy()
# print("Original array:")
# print(a)
# b[0][0] = 101
# b[1][2] = 202
# print("Copied array:")
# print(b)
# ================================================ zeros and ones =========================================
# a = zeros((3,4), dtype=int)
# print(a)
# b = ones((2,3), dtype=float)
# print(b)
# c = full((3,4), 7)
# print(c)
# ================================================ arrange and reshape =========================================
# a = arange(18).reshape(3, 6)
# print(a)
# b = arange(27)
# random.shuffle(b)
# b = b.reshape((3, 3, 3))
# print(b)
# ================================================ arrange and reshape =========================================
# a = linspace(1, 30)
# c = linspace(1, 10, 5)
# print(a)
# print(c)

# a = diag(array([1, 2, 3, 4]), k=4)
# print(a)

# a  = arange(1, 10)
# a = a.reshape(3, 3)
# print(a)
# b = linalg.det(a)
# d = linalg.eig(a)
# # c = linalg.inv(a)
# print(b)
# print(d)
# print(c)

# ================================================ polynomial =========================================

# Polymomial = np.polynomial.Polynomial
# x = np.array([1, 2, 3])
# y = np.array([4, 5, 6])

# points, stats = Polymomial.fit(x, y, deg=2, full=True)
# print(points)
# print(stats)

# a = poly1d([6, -2, 2])
# print(a)
# b = polyder(a)
# print(b)
# c = polyint(a)
# print(c)
# d = polyval(a, 5)
# print(d)

# e = roots(a)
# print(e)


# ================================================ fft =========================================
# x = datetime64('2024-02-25')
# y = x + arange(12)
# print(y)

m,n = 20, 5
def f(i):
    return (i % n == 0)

x = fromfunction(f, (m,), dtype=int)
print(x)

