# -*- coding: utf-8 -*-
"""
Created on Mon May 19 17:13:38 2025

@author: emanu
"""

3
import os
from datetime import timedelta, date, datetime
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import math
from matplotlib.ticker import MaxNLocator



df=pd.read_csv('Mactaquac_Offset_Gradient_MAF_9_AG.csv')

dates=df['Unnamed: 0']
dates = pd.to_datetime(dates, format='%Y-%m-%d')
data=df.iloc[:,1:]

a = float(input("Type a coefficient: "))

ele_min=min((data.min()))
ele_max=max((data.max()))

#=================================================lower decade
def floor_to_decade(number):
    return (math.floor(number / 10) * 10)

def upper_to_decade(number):
    return ((math.floor(number / 10) * 10)+1)

def upper_to_unit(number):
    return ((math.floor(number))+1)
#-------------------------------------------------


lower_ax1 = math.floor(ele_min)
upper_ax1 = math.floor(ele_max)+1

delta_t=(ele_max-ele_min)/a

delta_t_max=upper_to_unit(delta_t)
pos_range=(delta_t_max/2)




#===============================================Plot
fig, ax1 = plt.subplots(figsize=(12, 6),dpi=130)

plt.plot(dates,data, linewidth=1 )
# Instantiate a second axes that shares the same x-axis
ax2 = ax1.twinx()  
ax1.set_ylim(lower_ax1, 38)
ax1.yaxis.set_major_locator(MaxNLocator(integer=True))

ax2.set_ylim(0, delta_t_max)
ax1.set_ylabel('Pseudonode elevation (m) ' ,fontsize=20)
ax2.set_ylabel('1 ⁰C/m per division' ,fontsize=20) 
ax1.set_xlabel('Time',fontsize=20)
ax2.yaxis.set_major_locator(MaxNLocator(delta_t_max)) # Set maximum 5 ticks on y-axis

ax1.yaxis.set_tick_params(labelsize=16)
ax1.xaxis.set_tick_params(labelsize=16)
ax2.yaxis.set_tick_params(labelcolor='none')
ax2.tick_params(axis='both', which='major', length=16)

plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))  #'%Y-%m-%d'
#plt.xticks(size=16)
plt.xticks(dates[::183])

plt.show()