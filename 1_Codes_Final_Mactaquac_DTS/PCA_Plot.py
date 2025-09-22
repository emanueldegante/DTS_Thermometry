# -*- coding: utf-8 -*-
"""
Created on Mon Nov 25 11:56:06 2024

@author: ede7
"""

import pandas as pd
import numpy as np
from numpy import array
from numpy import diag
from numpy import dot
from numpy import zeros
from scipy.linalg import svd
import matplotlib.pyplot as plt
from datetime import timedelta, datetime
import seaborn as sns
import math
import matplotlib.dates as mdates

data = pd.read_csv('Figure_4_15.csv')

dates=data['Unnamed: 0']
dates = pd.to_datetime(dates, format='%Y-%m-%d')

df=data.iloc[:,0:]

num_comp=5



df=df.iloc[:,1:num_comp+1]

TEST=np.array(df)
T=TEST



x = (T.shape)[1]
#===============================Offset

j=.1   # offset

jj=j  # offset

#================================New Data Frame Creation

'''
T=pd.DataFrame(T)
a = T.iloc[:, 1]
a = pd.DataFrame(a)


for i in range(x):

    
    kl_div = T.iloc[:, i]+j
    kl_div = np.float64(kl_div)
    kl_div = pd.DataFrame(kl_div)
    a = pd.concat([a, kl_div], axis=1)
    j = j+jj
    print(i+1, kl_div)
    
fig = plt.figure(figsize=(16, 8), dpi=130)
plt.title('PCA', size=20)
plt.plot(a, linewidth=3.0, color='black')
plt.ylabel('Principal Component', size=20)
plt.yticks([])
plt.xticks([])
'''
#=======================Reverse


T=np.array(T)


R=np.fliplr(T)


R=pd.DataFrame(R)
a = R.iloc[:, 1]
a = pd.DataFrame(a)


for i in range(x):

    
    kl_div = R.iloc[:, i]+j
    kl_div = np.float64(kl_div)
    kl_div = pd.DataFrame(kl_div)
    a = pd.concat([a, kl_div], axis=1)
    j = j+jj
    print(i+1, kl_div)
    
fig=plt.figure(figsize=(12,6),dpi=130)

plt.plot(dates,a, linewidth=1.5, color='black')
#plt.ylabel('Principal Components', size=20)
plt.tick_params(left = False, right = False , labelleft = False) 

plt.xlabel('Time',fontsize=18)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))  #'%Y-%m-%d'
plt.xticks(size=16)
plt.xticks(dates[::183])

plt.show()

