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

df=pd.read_csv('Figure_5_9.csv')

dates_1=df['Date_1']
dates_1 = pd.to_datetime(dates_1, format='%Y-%m-%d')


HP_29=df.iloc[:,1]
HP_26=df.iloc[:,2]
BH_29=df.iloc[:,3]
BH_26=df.iloc[:,4]



#=================================================lower decade

#===============================================Plot
fig, ax1 = plt.subplots(figsize=(12, 6),dpi=130)

ax1.plot(dates_1,HP_29, linewidth=1 )
ax1.plot(dates_1,HP_26, linewidth=1 )
ax1.plot(dates_1,BH_26, linewidth=1 )
ax1.plot(dates_1,BH_29, linewidth=1, color='red' )




ax1.set_ylabel('Temperature (°C) ' ,fontsize=20)
#ax2.set_ylabel('Temperature  ⁰C' ,fontsize=16) 
ax1.set_xlabel('Time',fontsize=20)
ax1.yaxis.set_tick_params(labelsize=16)
ax1.xaxis.set_tick_params(labelsize=16)

plt.legend(["HP 29.3 m", "HP 25.5 m", "BH 26.4 m","BH 29.2 m"], 
           fontsize="13", loc ="upper right", ncol=1)

# Define shaded periods, Hot
shaded_periods_1 = [('2022-09-15', '2022-12-15'), ('2023-09-15', '2023-12-15'), ('2024-09-15', '2024-12-15')]

# Define shaded periods, Cold
shaded_periods_2 = [('2023-03-15', '2023-06-15'), ('2024-03-15', '2024-06-15')]

# Add vertical shadows
for start_date, end_date in shaded_periods_1:
    plt.axvspan(pd.to_datetime(start_date), pd.to_datetime(end_date), color='red', alpha=0.2)
    
for start_date, end_date in shaded_periods_2:
    plt.axvspan(pd.to_datetime(start_date), pd.to_datetime(end_date), color='blue', alpha=0.2)




plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))  #'%Y-%m-%d'
plt.xticks(size=16)
plt.xticks(dates_1[::186])

plt.show()