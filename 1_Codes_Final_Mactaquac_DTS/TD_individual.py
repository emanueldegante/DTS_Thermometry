# -*- coding: utf-8 -*-
"""
Created on Sat Mar  1 00:43:46 2025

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


df=pd.read_csv('DTS_daily_Total_Interpolated.csv')

df_ele=df.iloc[:,1:]
r=df_ele.columns.tolist()
r=np.array(r)
r=np.float64(r)


time=df['Unnamed: 0']

df_t=np.transpose(df)

df_t2=df_t.iloc[1:,:]
df_t2=np.array(df_t2)
df_new = pd.DataFrame(df_t2, columns=[time])

#==========================================================Change and select dates proficles

d_1=str('2022-04-15')



x_1= df_new[d_1]


#==============================================Plot profile Elevation vs Temperature ft
fig=plt.figure(figsize=(5,10),dpi=160)
ax1=plt.subplot(111)
ax2 = ax1.twinx()
ax2.set_ylabel('Elevation (feet)',fontsize=24)    
ax1.set_ylabel('Slant Depth (m)',fontsize=24)
ax1.set_ylim(49.36,0)
ax2.set_ylim(2.45,137.36) # Modify this axis for elevation visualization - ft
ax1.set_xlim(-5,20)     # Modify this axis for temperature visualization
ax2.yaxis.set_tick_params(labelsize=24)
ax1.yaxis.set_tick_params(labelsize=24)
ax1.xaxis.set_tick_params(labelsize=24)



ax1.grid(b=True,axis='x',color='grey',lw=0.6,linestyle=':')
plt.grid(b=True,which='major',color='grey',lw=0.6,linestyle=':')

plt.title('Mactaquac Borehole DTS \n Elevation vs Temperature \n Jun 2022 - Jun 2023', fontsize=16)
plt.plot(x_1, r, label=d_1,color='blue', linewidth=3)



ax1.set_xlabel('Temperature (⁰C)',fontsize=24)
plt.legend(loc='lower left', fontsize=18)
plt.show()


#==============================================Plot profile Elevation vs Temperature Metres

r1=r *.3048

fig=plt.figure(figsize=(5,10),dpi=160)
ax1=plt.subplot(111)
ax2 = ax1.twinx()
#ax2.set_ylabel('Elevation (m)',fontsize=20)    
ax1.set_ylabel('Slant Depth (m)',fontsize=24)
ax1.set_ylim(49.36,0)
ax2.set_ylim(0.75,41.86) # Modify this axis for elevation visualization - ft
ax1.set_xlim(-5,20)     # Modify this axis for temperature visualization
#ax1.set_ylim(43.43,0.98)    # Secondary - To make it match with other DTS
#ax2.set_ylim(5.68,41.03) # Secondary - To make it match with other DTS 
#ax1.set_xlim(0,25)     # Modify this axis for temperature visualization
ax2.yaxis.set_tick_params(labelsize=.2)
ax1.yaxis.set_tick_params(labelsize=24)
ax1.xaxis.set_tick_params(labelsize=24)



ax1.grid(b=True,axis='x',color='grey',lw=0.6,linestyle=':')
plt.grid(b=True,which='major',color='grey',lw=0.6,linestyle=':')

#plt.title('Mactaquac Borehole DTS \n Elevation vs Temperature \n Jun 2022 - Jun 2023', fontsize=16)
plt.plot(x_1, r1, label=d_1,color='blue', linewidth=2.5)


ax1.set_xlabel('Temperature (⁰C)',fontsize=24)
plt.legend(loc='lower right', fontsize=18)
plt.show()