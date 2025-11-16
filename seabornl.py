# -*- coding: utf-8 -*-
"""
Created on Sun Nov  9 15:30:13 2025

@author: abdal
"""

import seaborn as sns
import pandas as pd
import numpy as np


data = np.random.multivariate_normal([0,0], [[5,2],[2,2]] , size= 200)
data = pd.DataFrame(data, columns=['x', 'y'])

# sns.kdeplot(data)
# for col in 'xy':
#     sns.kdeplot(data[col], shade=True)

# with sns.axes_style('white'):
#     sns.jointplot(x="x", y="y", data=data, kind='hex')