# -*- coding: utf-8 -*-
"""
Created on Mon Jan 27 13:16:23 2025

@author: emanu
"""


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt




#=================================================Data Selection    Lag - Days
df=pd.read_csv('Figure_4_31.csv')
ele=df['Elevation']
ave=df['Average']
smo=df['Lag_Days_Snmoothed']
lil=df['Local Linear Interpolation']
lig=df['Optimal Linear Interpolation']

lw=3



fig=plt.figure(figsize=(12,6),dpi=130)
plt.plot(ave,ele, linewidth=lw)
plt.plot(smo,ele, linewidth=lw)
plt.plot(lil,ele, linewidth=lw)
#plt.plot(lig,ele, linewidth=lw)

plt.ylim(min(ele),max(ele))
plt.xlim(0,141)   # modify manualy

plt.legend(loc='upper right')
plt.ylabel('Borehole DTS Elevation (m)', fontsize=16)
plt.xlabel('Lag (days)', fontsize=16)
#plt.title('Mactaquac \n After Grouting', fontsize=30)
plt.xticks(fontsize=25)
plt.xticks(np.arange(0,160,20))      # modify Manualy
plt.yticks(np.arange(24,34,2))            # Modify Manualy
#plt.savefig('lag_days.png')
plt.xticks(fontsize=16)
plt.yticks(fontsize=16)
plt.legend(["Average", "Smoothed_MAF", "Linear Interpolation"], 
           fontsize="16", loc ="upper right")
plt.show()

