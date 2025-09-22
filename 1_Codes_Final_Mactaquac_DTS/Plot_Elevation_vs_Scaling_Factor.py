# -*- coding: utf-8 -*-
"""
Created on Mon Jan 27 13:16:23 2025

@author: emanu
"""



#=================================================Data Selection    Scaling-Factor

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_csv('Figure_4_29.csv')
ele=df['Elevation']
lag=df['Polinomial']
smooth=df['KLT']



fig=plt.figure(figsize=(12,6),dpi=130)
plt.plot(smooth, ele,'o-', color = 'blue', linewidth=3, markersize=3)
plt.plot(lag,ele, 's-', color = 'red', linewidth=3,     markersize=3)

plt.ylim(min(ele),max(ele))
plt.xlim(0,101)   # modify manualy

plt.legend(loc='upper right')
plt.ylabel('Borehole DTS Elevation (m)', fontsize=20)
plt.xlabel('Scaling factor', fontsize=20)
#plt.title('Mactaquac \n After Grouting', fontsize=30)
plt.xticks(fontsize=20)
plt.xticks(np.arange(0,121,20))      # modify Manualy
plt.yticks(np.arange(21,36,2))            # Modify Manualy
#plt.savefig('lag_days.png')
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
plt.legend(["Calculated", "Smoothed"], fontsize="20", loc ="lower right")
plt.show()  