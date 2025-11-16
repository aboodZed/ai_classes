# -*- coding: utf-8 -*-
"""
Created on Sun Nov  9 16:48:24 2025

@author: abdal
"""

import numpy as np
import matplotlib.pyplot as plt
import scipy as sc

# def f(x):
#     return x**2 - 5*x + 6

# a = sc.optimize.fminbound(f, x1=1, x2=30, xtol=0.1, full_output=True, disp=3)

# print(a)

# def func(x, a, b, c):
#     return a * np.exp(-b * x) + c
  
# xdata = np.linspace(0,4,50)
# y = func(xdata, 2.5, 1.3, 0.5)
# np.random.seed(1725)

# y_noise = 0.2 * np.random.normal(size=xdata.size)

# ydata= y + y_noise
# plt.plot(xdata, ydata, 'b-', label='data')

# popt, pcov = sc.optimize.curve_fit(func, xdata, ydata)
# plt.plot(xdata, func(xdata,*popt), 'r-', label='fit: a=%5.3f, b=%5.3f, c=%5.3f' % tuple(popt))

# popt, pcov = sc.optimize.curve_fit(func, xdata, ydata, bounds=(0,[3., 1., 0.5]))
# # 
# plt.plot(xdata, func(xdata, *popt), 'g--', label='fit: a=%5.3f, b=%5.3f, c=%5.3f' % tuple(popt))

# plt.xlabel('x')
# plt.ylabel('y')
# plt.legend()

# plt.show()

