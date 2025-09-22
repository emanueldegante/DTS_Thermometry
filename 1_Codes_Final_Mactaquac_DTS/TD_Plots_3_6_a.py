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

#d_1=str('2022-06-15')
#d_2=str('2022-06-29')
#d_3=str('2022-07-13')
#d_4=str('2022-07-27')
#d_5=str('2022-08-10')
#d_6=str('2022-08-24')
#d_7=str('2022-09-07')
#d_8=str('2022-09-21')
#d_9=str('2022-10-05')
#d_10=str('2022-10-19')
#d_11=str('2022-11-02')
d_12=str('2022-11-16')
d_13=str('2022-11-30')
d_14=str('2022-12-14')
d_15=str('2022-12-28')
d_16=str('2023-01-11')
d_17=str('2023-01-25')
d_18=str('2023-02-04')

d_19=str('2023-02-04')
d_20=str('2023-02-16')
d_21=str('2023-03-02')
d_22=str('2023-03-16')
d_23=str('2023-03-30')
#d_25=str('2023-04-27')
#d_26=str('2023-05-11')
#d_27=str('2023-05-25')
#d_28=str('2023-06-08')

'''
x_1= df_new[d_1]
x_2= df_new[d_2]
x_3= df_new[d_3]
x_4= df_new[d_4]
x_5= df_new[d_5]
x_6= df_new[d_6]
x_7= df_new[d_7]
x_8= df_new[d_8]
x_9= df_new[d_9]
x_10=df_new[d_10]
x_11=df_new[d_11]
'''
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

'''
x_24=df_new[d_24]
x_25=df_new[d_25]
x_26=df_new[d_26]
x_27=df_new[d_27]
x_28=df_new[d_28]
'''
#==============================================Plot profile Elevation vs Temperature ft
fig=plt.figure(figsize=(5,10),dpi=160)
ax1=plt.subplot(111)
ax2 = ax1.twinx()
ax2.set_ylabel('Elevation (feet)',fontsize=15)    
ax1.set_ylabel('Slant Depth (m)',fontsize=15)
ax1.set_ylim(49.36,0)
ax2.set_ylim(2.45,137.36) # Modify this axis for elevation visualization - ft
ax1.set_xlim(0,20)     # Modify this axis for temperature visualization
ax2.yaxis.set_tick_params(labelsize=16)
ax1.yaxis.set_tick_params(labelsize=16)
ax1.xaxis.set_tick_params(labelsize=16)

#ax2.set_yticklabels([])
#ax2.set_yticks([])


ax1.grid(b=True,axis='x',color='grey',lw=0.6,linestyle=':')
plt.grid(b=True,which='major',color='grey',lw=0.6,linestyle=':')

plt.title('Mactaquac Borehole DTS \n Elevation vs Temperature \n Jun 2022 - Jun 2023', fontsize=16)
'''
plt.plot(x_1, r, label=d_1,color='#C0392B')
plt.plot(x_2, r, label=d_2,color='#E74C3C')
plt.plot(x_3, r, label=d_3,color='#CB4335')
plt.plot(x_4, r, label=d_4,color='#E59866')
plt.plot(x_5, r, label=d_5,color='#D35400')
plt.plot(x_6, r, label=d_6,color='#A04000')
plt.plot(x_7, r, label=d_7,color='#F39C12')
plt.plot(x_8, r, label=d_8,color='#D68910')
plt.plot(x_9, r, label=d_9,color='#9C640C')
plt.plot(x_10,r, label=d_10,color='#F7DC6F')
plt.plot(x_11,r, label=d_11,color='#F7DC6F')
'''
plt.plot(x_12,r, label=d_12,color='#F9E79F')
plt.plot(x_13,r, label=d_13,color='#239B56')
plt.plot(x_14,r, label=d_14,color='#2ECC71')
plt.plot(x_15,r, label=d_15,color='#82E0AA')
plt.plot(x_16,r, label=d_16,color='#117A65')
plt.plot(x_17,r, label=d_17,color='#45B39D')
plt.plot(x_18,r, label=d_18,color='#73C6B6')

plt.plot(x_19,r, label=d_19,color='#2874A6')
plt.plot(x_20,r, label=d_20,color='#2471A3')
plt.plot(x_21,r, label=d_21,color='#7FB3D5')
plt.plot(x_22,r, label=d_22,color='#5B2C6F')
plt.plot(x_23,r, label=d_23,color='#8E44AD')

'''
plt.plot(x_24,r, label=d_24,color='#BB8FCE')
plt.plot(x_25,r, label=d_25,color='#633974')
plt.plot(x_26,r, label=d_26,color='#884EA0')
plt.plot(x_27,r, label=d_27,color='#AF7AC5')
plt.plot(x_28,r, label=d_28,color='#D7BDE2')
'''


ax1.set_xlabel('Temperature (°C)',fontsize=16)
plt.legend(loc='lower right')
plt.show()
ax1.set_xlabel('Temperature (°C)',fontsize=13)
plt.legend(loc='lower left')
plt.show()


#==============================================Plot profile Elevation vs Temperature Metres

r1=r*.3048

fig=plt.figure(figsize=(5,10),dpi=160)
ax1=plt.subplot(111)
ax2 = ax1.twinx()
#ax2.set_ylabel('Elevation (m)',fontsize=16)    
ax1.set_ylabel('Slant Depth (m)',fontsize=16)
ax1.set_ylim(49.36,0)
ax2.set_ylim(0.75,41.86) # Modify this axis for elevation visualization - ft
ax1.set_xlim(0,20)     # Modify this axis for temperature visualization
#ax1.set_ylim(43.43,0.98)    # Secondary - To make it match with other DTS
#ax2.set_ylim(5.68,41.03) # Secondary - To make it match with other DTS 
#ax1.set_xlim(0,25)     # Modify this axis for temperature visualization
ax2.yaxis.set_tick_params(labelsize=16)
ax1.yaxis.set_tick_params(labelsize=16)
ax1.xaxis.set_tick_params(labelsize=16)

ax2.set_yticklabels([])
#ax2.set_yticks([])

ax1.grid(b=True,axis='x',color='grey',lw=0.6,linestyle=':')
plt.grid(b=True,which='major',color='grey',lw=0.6,linestyle=':')

#plt.title('Mactaquac Borehole DTS \n Elevation vs Temperature \n Jun 2022 - Jun 2023', fontsize=16)

'''
plt.plot(x_1, r1, label=d_1,color='#C0392B')
plt.plot(x_2, r1, label=d_2,color='#E74C3C')
plt.plot(x_3, r1, label=d_3,color='#CB4335')
plt.plot(x_4, r1, label=d_4,color='#E59866')
plt.plot(x_5, r1, label=d_5,color='#D35400')
plt.plot(x_6, r1, label=d_6,color='#A04000')
plt.plot(x_7, r1, label=d_7,color='#F39C12')
plt.plot(x_8, r1, label=d_8,color='#D68910')
plt.plot(x_9, r1, label=d_9,color='#9C640C')
plt.plot(x_10,r1, label=d_10,color='#F7DC6F')
plt.plot(x_11,r1, label=d_11,color='#F7DC6F')
'''

plt.plot(x_12,r1, label=d_12,color='#C0392B')
plt.plot(x_13,r1, label=d_13,color='#CB4335')
plt.plot(x_14,r1, label=d_14,color='#D35400')
plt.plot(x_15,r1, label=d_15,color='#F39C12')
plt.plot(x_16,r1, label=d_16,color='#9C640C')
plt.plot(x_17,r1, label=d_17,color='#F7DC6F')
plt.plot(x_18,r1, label=d_18,color='#239B56')

plt.plot(x_19,r1, label=d_19,color='#82E0AA')
plt.plot(x_20,r1, label=d_20,color='#45B39D')
plt.plot(x_21,r1, label=d_21,color='#2874A6')
plt.plot(x_22,r1, label=d_22,color='#7FB3D5')
plt.plot(x_23,r1, label=d_23,color='#BB8FCE')




'''
plt.plot(x_24,r1, label=d_24,color='#BB8FCE')
plt.plot(x_25,r1, label=d_25,color='#633974')
plt.plot(x_26,r1, label=d_26,color='#884EA0')
plt.plot(x_27,r1, label=d_27,color='#AF7AC5')
plt.plot(x_28,r1, label=d_28,color='#D7BDE2')
'''
ax1.set_xlabel('Temperature (°C)',fontsize=16)
plt.legend(loc='lower right')
plt.show()