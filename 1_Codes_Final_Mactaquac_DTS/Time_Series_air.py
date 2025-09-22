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

df=pd.read_csv('Air_Temp_Fredericton_Daily.csv')

dates_1=df['Time']
dates_1 = pd.to_datetime(dates_1, format='%Y-%m-%d')


data=df.iloc[:,1:]



#=================================================lower decade

#===============================================Plot
fig, ax1 = plt.subplots(figsize=(12, 6),dpi=130)

ax1.plot(dates_1,data, linewidth=1 )



ax1.set_ylabel('Temperature (°C) ' ,fontsize=20)
#ax2.set_ylabel('Temperature  ⁰C' ,fontsize=16) 
ax1.set_xlabel('Time',fontsize=20)
ax1.yaxis.set_tick_params(labelsize=16)
ax1.xaxis.set_tick_params(labelsize=16)

#plt.legend(["39.03 m", "31.26 m", "23.64 m","15.81 m", "7.7 m", "5.68 m"], 
#           fontsize="13", loc ="upper right", ncol=1)


plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y'))  #'%Y-%m-%d'
plt.xticks(size=16)
plt.xticks(dates_1[::366])

plt.show()