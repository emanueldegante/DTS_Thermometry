# -*- coding: utf-8 -*-
"""
Created on Mon May 19 17:13:38 2025

@author: emanu
"""


import os
from datetime import timedelta, date, datetime
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import math

df=pd.read_csv('Figure_5_3_b.csv')

dates=df['Time']
dates = pd.to_datetime(dates, format='%Y-%m-%d')

data_1=df.iloc[:,2]
data_2=df.iloc[:,1]

prim_max=max(data_1)
prim_min=min(data_1)

sec_max=max(data_2)
sec_min=min(data_2)

lim_sec_max=math.floor(sec_max)+7
lim_sec_min=math.floor(sec_min)-2

#=================================================lower decade


#===============================================Plot
fig, ax1 = plt.subplots(figsize=(12, 6),dpi=130)

ax1.plot(dates,data_1, linewidth=1, color='red', label='Temperature difference')
#Instantiate a second axes that shares the same x-axis
ax2 = ax1.twinx()  
ax1.set_ylim(prim_min, prim_max)
ax2.set_ylim(lim_sec_min, lim_sec_max)

ax2.plot(dates,data_2, linewidth=1 , label='Air temperature')

ax1.set_ylabel('Temperature difference (⁰C) ' ,fontsize=20)
ax2.set_ylabel('Air temperature (⁰C) ' ,fontsize=20)


ax1.set_xlabel('Time',fontsize=20)
ax1.yaxis.set_tick_params(labelsize=16)
ax2.yaxis.set_tick_params(labelsize=16)
ax1.xaxis.set_tick_params(labelsize=16)

lines, labels = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax2.legend(lines + lines2, labels + labels2, loc='lower right', ncol=2, fontsize=14)

#ax1.legend(["Temperature difference", "Air temperature"], 
#           fontsize="13", loc ="upper right", ncol=1)

plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y'))  #'%Y-%m-%d'
#plt.xticks(size=16)
plt.xticks(dates[::366])

plt.show()