# -*- coding: utf-8 -*-
"""
Created on Mon Jan 27 13:16:23 2025

@author: emanu
"""


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt




#=================================================Data Selection    Lag - Days
df=pd.read_csv('Figure_4_23.csv')
ele=df['elevation']
Apr_15=df['Lag_days_Apr_2015']
Apr_16=df['Lag_days_Apr_2016']
Apr_20=df['Lag_days_Apr_2020']
Apr_21=df['Lag_days_Apr_2021']
Apr_22=df['Lag_days_Apr_2022']

lw=3

fig=plt.figure(figsize=(12,6),dpi=130)
plt.plot(Apr_15,ele, linewidth=lw)
plt.plot(Apr_16,ele, linewidth=lw)
plt.plot(Apr_20,ele, linewidth=lw)
plt.plot(Apr_21,ele, linewidth=lw)
plt.plot(Apr_22,ele, linewidth=lw)

plt.ylim(min(ele),max(ele))
plt.xlim(0,141)   # modify manualy

plt.legend(loc='upper right')
plt.ylabel('Borehole DTS Elevation (m)', fontsize=20)
plt.xlabel('Lag (days)', fontsize=20)
#plt.title('Mactaquac \n After Grouting', fontsize=30)
plt.xticks(fontsize=20)
plt.xticks(np.arange(0,160,20))      # modify Manualy
plt.yticks(np.arange(24,34,2))            # Modify Manualy
#plt.savefig('lag_days.png')
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
plt.legend(["Apr_2015", "Apr_2016", "Apr_2020", "Apr_2021" , "Apr_2022"], 
           fontsize="16", loc ="upper right")
plt.show()

