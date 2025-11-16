import matplotlib.pyplot as plt 
import matplotlib.patches as pat
import numpy as np
# from mpl_toolkits.mplot3d import Axes3D
# plt.style.use('ggplot')

# x = np.linspace(0, 10)
# y = np.sin(x)

# def p1(x): return x**2 + 2*x - 5
# def p2(x): return np.cos(x) * 40

# ax = plt.axes().set(xlabel='degree', ylabel='Sin')
# plt.plot(x, p1(x), x, p2(x), marker='o', markersize = 2)

# x = np.arange(0,10,0.005)
# -----------------------------------------------------
# plt .plot(x, x+1, linestyle = 'solid')
# plt .plot(x, x+2, linestyle = '-')
# plt .plot(x, x+7, linestyle = 'dashed')
# plt .plot(x, x+8, linestyle = '--')
# plt .plot(x, x+13, linestyle = 'dashdot')
# plt .plot(x, x+14, linestyle = '-.')
# plt .plot(x, x+19, linestyle = 'dotted')
# plt .plot(x, x+20, linestyle = ':')

# plt.plot(x,x + 10, 'g--')
# -----------------------------------------------------

# x = np.linspace(0, 10, 500)
# y = np .cumsum(np.random.randn(500, 6), 0)

# plt.plot(x, y)
# -----------------------------------------------------

# def extract_data(filename):
#     infile = open(filename, 'r')
#     infile.readline()
#     numbers = []
#     for line in infile:
#         words = line.split()
#         number = float(words[1])
#         numbers.append(number)
#     infile.close()
#     return numbers

# values = extract_data('D:\\pythonProjects\\learning\\test\\5.text')
# print(values)
# month_indices = range(1,13)
# plt.plot(month_indices, values[:-1], '*r')
# -----------------------------------------------------

# x = np.random.rand(200)
# y = np.random.rand(200)
# z = np.random.rand(200)


# plt.scatter(x, y, c=z, alpha=0.3)
# plt.colorbar()
# -----------------------------------------------------

# data = np.random.randn(5000)
#, histtype='step', normed=True, alpha=0.5
# plt.hist(data, bins=100, color='g')

# -----------------------------------------------------

# mean = [0,0]
# cov= [[1,1], [1,2]]
# x,y = np.random.multivariate_normal(mean, cov, 100000).T

# plt.hist2d(x, y, bins=30, cmap='Blues')

# def f(x, y):
#     # return np.sin(x) ** 10 + np.cos(10 + y * x)
#     return (1-x/2+x**5+y**3)*np.exp(-x**2-y**2)

    
# x = np.linspace(-3, 3, 250)
# y = np.linspace(-3, 3, 250)

# X, Y = np.meshgrid(x, y)
# Z = f(X, Y)

# plt.contourf(X, Y, Z, 8, alpha=.75, cmap='jet')
# -----------------------------------------------------

# fig = plt.figure()
# ax = fig.add_subplot(111, projection='3d')  # <-- this is the key change
# x = np.arange(-4,4,0.25)
# y = np.arange(-4,4,0.25)

# x, y = np.meshgrid(x, y)
# r = np.sqrt(x**2 + y**2)
# z = np.sin(r)

# ax.plot_surface(x, y, z, cmap='hot')
# plt.show()
# -----------------------------------------------------

# x = np.linspace(0, 100)
# plt .subplot(221)
# y = 3*x
# plt.plot(x, y, c='r')
# plt.subplot(222)
# y = -3*x
# plt.plot(x, y, c='g')
# plt.subplot(2,2,3)
# y = x**2
# plt.plot(x,y, c='b')
# plt.subplot(2,2,4)
# y = x**0.5
# plt.plot(x,y,c='k')
# -----------------------------------------------------

# plt.annotate('fit point', xy=(40,6), xytext=(50, 3),
#              arrowprops=dict(color='b'))

# plt.subplots_adjust(left=0, right=1.5, bottom=0, top=1.5, wspace=0.1, hspace=0.1)

# x = np.linspace(-10, 10, 1000)
# I = np.cos(x) * np.sin(x[:, np.newaxis])

# speckles = (np.random.random(I.shape) < 0.01)
# I[speckles] = np.random.normal(0,3,np.count_nonzero(speckles))

# plt.figure(figsize=(10, 3.5))
# plt. imshow(I, cmap='RdBu')
# plt.colorbar()
# plt.clim(-1, 1)
# -----------------------------------------------------

# x = np.linspace(-10, 10, 1000)
# fig, ax = plt.subplots()
# plt.axis('equal')

# y = np.sin(x[:, np.newaxis] + np.pi * np.arange(0,2, 0.5))

# lines = plt.plot(x,y)
# plt.legend(lines[:4], ['Cost', 'Time', 'Effort', 'Problems'])
# -----------------------------------------------------

# c = pat.Polygon(((-7,-7), (0,8), (5,-7), (8,0),
#                  (0,-3), (3,8),(0,10), (-10, 5)), color='b')

# ax = plt.axes()
# ax.set_xlim(-10,10)
# ax.set_ylim(-10,10)
# ax.add_patch(c)
# -----------------------------------------------------
a = plt.imread('D:\\pythonProjects\\learning\\test\\10.jpg')
# print(a.shape)
# print('000000000000000000000')
# print(a)

plt.subplot(221)
plt.imshow(a)

# x = a[:,:,0]
# plt.subplot(222)
# plt.imshow(x)

# y = a[:,:,1]
# plt.subplot(223)
# plt.imshow(y)

# z = a[:,:,2]
# plt.subplot(224)
# plt.imshow(z)

x = a[1500:2000,750:1250,:]
x = x[::10,::10]
plt.subplot(222)
plt.imshow(x)

 
