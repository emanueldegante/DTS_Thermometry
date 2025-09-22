# -*- coding: utf-8 -*-
"""
Created on Mon May 26 11:44:40 2025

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


y_1=str(2022)
y_2=str(2023)

d_9=str(y_1+'-10-05')
d_10=str(y_1+'-10-19')
d_11=str(y_1+'-11-02')
d_12=str(y_1+'-11-16')
d_13=str(y_1+'-11-30')
d_14=str(y_1+'-12-14')
d_15=str(y_1+'-12-28')
d_16=str(y_2+'-01-11')
d_17=str(y_2+'-01-25')
d_18=str(y_2+'-02-04')
d_19=str(y_2+'-02-04')
d_20=str(y_2+'-02-16')
d_21=str(y_2+'-03-02')
d_22=str(y_2+'-03-16')
d_23=str(y_2+'-03-30')
d_24=str(y_2+'-04-13')
d_25=str(y_2+'-04-27')
d_26=str(y_2+'-05-11')
d_27=str(y_2+'-05-25')
d_28=str(y_2+'-06-08')



x_10=df_new[d_10]
x_11=df_new[d_11]
x_12=df_new[d_12]    
x_13=df_new[d_13]
x_14=df_new[d_14]
x_15=df_new[d_15] 
x_16=df_new[d_16]
x_17=df_new[d_17]
x_18=df_new[d_18]

x_19=df_new[d_19]
x_20=df_new[d_20]
x_21=df_new[d_21]
x_22=df_new[d_22]
x_23=df_new[d_23]
x_24=df_new[d_24]
x_25=df_new[d_25]
x_26=df_new[d_26]
x_27=df_new[d_27]
x_28=df_new[d_28]



#==============================================Plot profile Elevation vs Temperature Metres

r1=r*.3048

fig=plt.figure(figsize=(5,10),dpi=160)
ax1=plt.subplot(111)
ax2 = ax1.twinx()
ax2.set_ylabel('Elevation (m)',fontsize=20)    
ax1.set_ylabel('Slant Depth (m)',fontsize=20)
ax1.set_ylim(49.36,0)
ax2.set_ylim(0.75,41.86) # Modify this axis for elevation visualization - ft
ax1.set_xlim(-3,20)     # Modify this axis for temperature visualization
#ax1.set_ylim(43.43,0.98)    # Secondary - To make it match with other DTS
#ax2.set_ylim(5.68,41.03) # Secondary - To make it match with other DTS 
#ax1.set_xlim(0,25)     # Modify this axis for temperature visualization
ax2.yaxis.set_tick_params(labelsize=20)
ax1.yaxis.set_tick_params(labelsize=20)
ax1.xaxis.set_tick_params(labelsize=20)


ax1.set_xticks(np.arange(0,22,10))

#ax2.set_yticklabels([])
#ax2.set_yticks([])

#ax1.set_yticklabels([])
#ax1.set_yticks([])

ax1.grid(b=True,axis='x',color='grey',lw=0.6,linestyle=':')
plt.grid(b=True,which='major',color='grey',lw=0.6,linestyle=':')

plt.title('Oct '+y_1+'- Jun '+y_2, fontsize=20)



plt.plot(x_10,r1, label=d_10,color='#C0392B')
plt.plot(x_11,r1, label=d_11,color='#E74C3C')
plt.plot(x_12,r1, label=d_12,color='#E59866')
plt.plot(x_13,r1, label=d_13,color='#D35400')
plt.plot(x_14,r1, label=d_14,color='#F39C12')
plt.plot(x_15,r1, label=d_15,color='#D68910')
plt.plot(x_16,r1, label=d_16,color='#F7DC6F')
plt.plot(x_17,r1, label=d_17,color='#F9E79F')
plt.plot(x_18,r1, label=d_18,color='#239B56')
plt.plot(x_19,r1, label=d_19,color='#82E0AA')
plt.plot(x_20,r1, label=d_20,color='#45B39D')
plt.plot(x_21,r1, label=d_21,color='#73C6B6')
plt.plot(x_22,r1, label=d_22,color='#2874A6')
plt.plot(x_23,r1, label=d_23,color='#7FB3D5')
plt.plot(x_24,r1, label=d_24,color='#5B2C6F')
plt.plot(x_25,r1, label=d_25,color='#BB8FCE')
plt.plot(x_26,r1, label=d_26,color='#884EA0')
plt.plot(x_27,r1, label=d_27,color='#AF7AC5')
plt.plot(x_28,r1, label=d_28,color='#D7BDE2')

ax1.set_xlabel('Temperature (°C)',fontsize=20)
plt.legend(loc='lower right')
plt.show()