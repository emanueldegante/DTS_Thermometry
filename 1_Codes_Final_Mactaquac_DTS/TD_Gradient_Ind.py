# -*- coding: utf-8 -*-
"""
Created on Wed May 28 19:08:28 2025

@author: emanu
"""


import os
from datetime import timedelta, date, datetime
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
plt.style.use('seaborn-white')


df=pd.read_csv('DTS_daily_Total.csv')

date_ini_DTS_1=str('2022-10-15')



date_ini = datetime.strptime(date_ini_DTS_1, "%Y-%m-%d")


anm_1=df[(df['Unnamed: 0'] == date_ini_DTS_1) ] #Air database
anm_1.reset_index(inplace=True, drop=True)

df2=anm_1.iloc[:,1:]
ave=df2.mean()


elevation=anm_1.columns         #========= Elevation creation as numpy array
elevation=elevation[1:]
elevation=np.array(elevation)
elevation=pd.DataFrame(elevation)
elevation.to_csv('elevation.csv')
df2=pd.read_csv('elevation.csv')
df3=df2.iloc[:,1:]
os.remove('elevation.csv')
elevation=df3
elevation=np.array(elevation)
elevation=elevation


ele_grad=np.gradient(ave)


#==============================================Plot


fig=plt.figure(figsize=(5,10),dpi=160)
ax1=plt.subplot(111)
ax2 = ax1.twinx()
ax2.set_ylabel('Elevation (m)',fontsize=24)    
#ax1.set_ylabel('Slant Depth (m)',fontsize=20)
ax1.set_ylim(49.36,0)
ax2.set_ylim(0.746,41.86) # Modify this axis for elevation visualization - ft
ax1.set_xlim(-.5,.5)     # Modify this axis for temperature visualization
ax2.yaxis.set_tick_params(labelsize=24)
ax1.yaxis.set_tick_params(labelsize=.1)
ax1.xaxis.set_tick_params(labelsize=24)



ax1.grid(b=True,axis='x',color='grey',lw=0.6,linestyle=':')
plt.grid(b=True,which='major',color='grey',lw=0.6,linestyle=':')

#plt.title('Mactaquac DTS \n Elevation vs Temperature \n Temperature Gradient C/m', fontsize=15)

plt.plot(ele_grad, elevation,  label=date_ini_DTS_1, color='#ff0000', linewidth=2.5)
ax1.set_xlabel('Temperature Gradient (⁰C / m)',fontsize=24)
plt.legend(loc='lower right', fontsize=16)
plt.show()
