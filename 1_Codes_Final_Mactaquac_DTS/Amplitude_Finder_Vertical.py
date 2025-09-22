# -*- coding: utf-8 -*-
"""
Created on Wed Jan 22 00:40:03 2025

@author: emanu
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import math
import matplotlib.ticker as ticker

#=================================================Data Selection
df=pd.read_csv('Temp_offset_MF_2020-03-12_to_2024-01-03_MAF_9.csv')


df_ele=df.iloc[:,1:]
r=df_ele.columns.tolist()
r=np.array(r)
ele=np.float64(r)


new_frame=[]
#===========================================================Creation of Elevation-lag-correlation dataframe

for j in ele:
    
    #j=125.56
    j=str(j)
    p=df[j]
    max_temp=max(p)
    min_temp=min(p)
    
    amp=((max_temp)-(min_temp))/2
    
    j=float(j)
    
    amplitud={'elevation':j,
         'max':max_temp,
         'min':min_temp,
         'amplitud':amp}
    
    amplitud=pd.DataFrame([amplitud])
    
    new_frame.append(amplitud)
  

amp_calc=pd.concat(new_frame)


#=====================================================================================Lag Finder Automatic
x=amp_calc['elevation']
y=amp_calc['amplitud']

fig=plt.figure(figsize=(7,14),dpi=160)
plt.plot(y, x, color = 'blue', linewidth=4)
plt.xlim(0,1.1)
plt.ylim(min(x),33)
plt.legend(loc='upper right')
#plt.ylabel('Elevation (m)', fontsize=28)
plt.xlabel('Amplitude (⁰C/m)', fontsize=28)
#plt.title('Mactaquac Amplitud vs Elevation', fontsize=28)
plt.xticks(fontsize=28)
plt.yticks(fontsize=.1)
plt.yticks(np.arange(22,34,2))
#plt.yaxis.set_major_formatter(ticker.FormatStrFormatter('%0.1f'))
#plt.savefig('Amplitud.png')

#ax2.set_yticklabels([])
#ax2.set_yticks([])

#plt.set_yticklabels([])
#ax1.set_yticks([])

plt.show()
#=====================================================================================Save to csv file


#amp_calc.to_csv('amp_calculations.csv')