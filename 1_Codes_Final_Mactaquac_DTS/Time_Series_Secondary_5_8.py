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

df=pd.read_csv('Figure_5_8.csv')

dates_1=df['Time_1']
dates_1= pd.to_datetime(dates_1, format='%Y-%m-%d')
dates_2=df['Time_2']
dates_2= pd.to_datetime(dates_2, format='%Y-%m-%d')

air=df.iloc[:,1]
BH_29=df.iloc[:,3]
BH_26=df.iloc[:,4]



#=================================================lower decade


#===============================================Plot
fig, ax1 = plt.subplots(figsize=(12, 6),dpi=130)


ax1.plot(dates_2,BH_29, linewidth=1 , label='29.2 m', color='red')
ax1.plot(dates_2,BH_26, linewidth=1 , label='26.3 m', color='green')

#Instantiate a second axes that shares the same x-axis
ax2 = ax1.twinx()  

ax2.plot(dates_1,air, linewidth=1, color='blue', label='Air temperature')


ax1.set_ylabel('Temperature  (⁰C) ' ,fontsize=20)
ax2.set_ylabel('Air temperature (⁰C) ' ,fontsize=20)


ax1.set_xlabel('Time',fontsize=20)
ax1.yaxis.set_tick_params(labelsize=16)
ax2.yaxis.set_tick_params(labelsize=16)
ax1.xaxis.set_tick_params(labelsize=16)

lines, labels = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()

ax2.legend(lines + lines2, labels + labels2, loc='lower right', ncol=3, fontsize=14)

#ax1.legend(["Temperature difference", "Air temperature"], 
#           fontsize="13", loc ="upper right", ncol=1)

plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y'))  #'%Y-%m-%d'
#plt.xticks(size=16)
plt.xticks(dates_1[::366])

plt.show()