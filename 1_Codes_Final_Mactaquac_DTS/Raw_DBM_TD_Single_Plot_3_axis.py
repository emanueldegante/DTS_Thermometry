# -*- coding: utf-8 -*-
"""
Created on Mon Feb 17 00:55:25 2025

@author: emanu
"""

import os
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.dates import DateFormatter
import seaborn as sns
import pandas as pd
import numpy as np

# Handle date time conversions between pandas and matplotlib
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()


df=pd.read_csv('Data_set_Filtered_window_10_BG.csv')
df_2=pd.read_csv('1_DATA_PROCESSED_KL_TRANSFORM_BG.csv ' )

d_1=str('2016-09-15')

df_ele=df.iloc[:,1:]
r=df_ele.columns.tolist()
r=np.array(r)
r=np.float64(r)


time=df['Unnamed: 0']
df_t=np.transpose(df)
df_t2=df_t.iloc[1:,:]
df_t2=np.array(df_t2)
df_new = pd.DataFrame(df_t2, columns=[time])


time_2=df_2['Unnamed: 0']
df_t_2=np.transpose(df_2)
df_t2_2=df_t_2.iloc[1:,:]
df_t2_2=np.array(df_t2_2)
df_new_2 = pd.DataFrame(df_t2_2, columns=[time_2])

#==========================================================Change and select dates proficles




x_1= df_new[d_1]
x_2= df_new_2[d_1]



#==============================================Plot profile Elevation vs Temperature Metres

r1=r

fig=plt.figure(figsize=(5,10),dpi=160)
ax1=plt.subplot(111)
ax2 = ax1.twinx()
ax2.set_ylabel('Elevation (m)',fontsize=24)    
ax1.set_ylabel('Slant Depth (m)',fontsize=24)
ax1.set_ylim(24.29,8.9)
ax2.set_ylim(21.44,34.39) # Modify this axis for elevation visualization - ft
ax1.set_xlim(6,10)     # Modify this axis for temperature visualization
#ax1.set_ylim(43.43,0.98)    # Secondary - To make it match with other DTS
#ax2.set_ylim(5.68,41.03) # Secondary - To make it match with other DTS 
#ax1.set_xlim(0,25)     # Modify this axis for temperature visualization
ax2.yaxis.set_tick_params(labelsize=24)
ax1.yaxis.set_tick_params(labelsize=24)
ax1.xaxis.set_tick_params(labelsize=24)


ax3 = ax2.twiny()  # instantiate a second Axes that shares the same y-axis

ax3.set_xlabel('DBM - Temperature (°C) \n', fontsize=24)  # we already handled the x-label with ax1
ax3.xaxis.set_tick_params(labelsize=24)
ax3.set_xlim(6,10)     # Modify this axis for temperature visualization

#ax2.grid(b=True,axis='x',color='grey',lw=0.6,linestyle=':')
ax2.grid(b=True,which='major',color='grey',lw=0.6,linestyle=':')

plt.title(d_1 + '\n', fontsize=24)

ax2.plot(x_1, r1, label='DTS Data', color='red')
ax3.plot(x_2, r1, label='DBM Data', color='blue')



ax1.set_xlabel('\n DTS - Temperature (°C)',fontsize=24)
#fig.legend(loc='lower left', fontsize=15)
fig.legend(loc="lower left", bbox_to_anchor=(-.01,0), bbox_transform=ax1.transAxes, fontsize=18)

#plt.savefig('TS_plot_'+d_1+'.png')
plt.show()