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

df_1=pd.read_csv('Figure_3_8_a.csv')
df_2=pd.read_csv('Figure_3_8_b.csv')


#df = df.dropna(subset=['Date_1', 'Top Anomaly','Bottom Anomaly'])


df_1['Top Anomaly'] = df_1['Top Anomaly'].fillna(0)
df_1['Bottom Anomaly'] = df_1['Bottom Anomaly'].fillna(0)
df_2['Water Level'] = df_2['Water Level'].fillna(0)



dates_1=df_1['Date_1']
dates_1 = pd.to_datetime(dates_1, format='%Y-%m-%d')
dates_2=df_2['Date_2']
dates_2 = pd.to_datetime(dates_2, format='%Y-%m-%d')

top_an=df_1['Top Anomaly']
bot_an=df_1['Bottom Anomaly']
waar_lv=df_2['Water Level']




#=================================================lower decade

#===============================================Plot
fig, ax1 = plt.subplots(figsize=(12, 3),dpi=130)

plt.scatter(dates_2,waar_lv, linewidth=1,color='blue', s=1 )
plt.scatter(dates_1,top_an, linewidth=1, color='red' )
plt.scatter(dates_1,bot_an, linewidth=1, color='orange' )

# Instantiate a second axes that shares the same x-axis
#ax2 = ax1.twinx()  
#ax1.set_ylim(lower_ax1, upper_ax1)
#ax2.set_ylim(0, delta_t_max)
ax1.set_ylabel('Elevation  (m) ' ,fontsize=20)
ax1.set_ylim(34, 43)
#ax2.set_ylabel('Temperature  ⁰C' ,fontsize=16) 
ax1.set_xlabel('Time',fontsize=20)
ax1.yaxis.set_tick_params(labelsize=16)
ax1.xaxis.set_tick_params(labelsize=16)

plt.legend(["Water Level", "Top of anomaly", "Bottom of anomaly"], 
           fontsize="16", loc ="upper center", ncol=3)


#plt.show()


plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y'))  #'%Y-%m-%d'
plt.xticks(size=16)
plt.xticks(dates_1[::20])




plt.show()
