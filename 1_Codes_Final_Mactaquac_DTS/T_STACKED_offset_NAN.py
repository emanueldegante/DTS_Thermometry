# -*- coding: utf-8 -*-
"""
Created on Wed Mar  6 01:02:44 2024

@author: emanu
"""

import pandas as pd
import numpy as np
from numpy import array
from numpy import diag
from numpy import dot
from numpy import zeros
from scipy.linalg import svd
import matplotlib.pyplot as plt
from datetime import timedelta, datetime
import seaborn as sns
import math
import os

df=pd.read_csv('DTS_daily_Total_Interpolated_25_Jan_2025_m_Shallow_2_Dic_Mar.csv')
#df=pd.read_csv('Data_set_Filtered.csv')

df_ele=df.iloc[:,1:]
r=df_ele.columns.tolist()
r=np.array(r)
elevations=np.float64(r)

#==================================Elevation as Array
date_1=str('2014-01-01')         # date_1=str('2017-08-26 1:00')   for hourly samppling rate
date_2=str(date_1)


x=4047  # Range of Dates to analyze
z=14   # Every other sample rate
j=.2   # offset
jj=.2  # offset

#===================================
temp_ave=pd.DataFrame(elevations)

d=[]
d=pd.DataFrame(d)
dates_final=[]
#===========================================Temp Gradient Calculation
for i in range(0,x+1,z):
    #print(i)
    
    
    
    date_3 = datetime.strptime(date_2, "%Y-%m-%d")    #   (date_2, "%Y-%m-%d %H:%M")   for hourly sampling rate
    date_3 = date_3 + timedelta(days=i)               #   date_3 = date_3 + timedelta(hours=i)
    date_3 = date_3.strftime("%Y-%m-%d")              #   date_3.strftime('%Y-%m-%d %H:%M')   for hourly sampling rate
           
    norm_1=df[(df['Unnamed: 0'] == date_3)]
    
    norm_1.reset_index(inplace=True, drop=True)
    
    columns=(norm_1.shape[1])
    norm_1=norm_1.iloc[:,1:columns]
    norm_1=np.transpose(norm_1)
        
    norm_1=np.array(norm_1)
    
    norm_1=norm_1.reshape(-1)
    
    d={i:norm_1}
    temp_grad=pd.DataFrame(data=d)
    
    temp_ave=pd.concat([temp_ave,temp_grad], axis=1)

    dates_final.append(date_3)

dates_final=np.array(dates_final)   
#=========================Temp Gradient Calculation Close


#==========================================SVD Calculation
A=temp_ave.iloc[:,1:]                # Array to Analze

B=np.array(A)

kl=B                    # Activate this line if regular datased is desired to use

#========================== SVD Applied After median filter 
#------------------------- is applied to original dataset

#======== Create new data frame with offset

x=(kl.shape)[1]
#dates=kl.columns
kl=pd.DataFrame(kl)
a=kl.iloc[:,1]
a=pd.DataFrame(a)

i=1
for i in range(x):
    
    if np.isnan(i):
        continue
    
    kl_div=kl.iloc[:,i]+j 
    kl_div=np.float64(kl_div)
    kl_div=pd.DataFrame(kl_div)
    a=pd.concat([a,kl_div], axis=1)
    j=j+jj
    print(i+1, kl_div)


y_slan_min=(50.0684-(1.19585*elevations[-1]))
y_slan_max=(50.0684-(1.19585*elevations[0]))
offset=str(jj)
#================================  Plotting options
i=str(i)
z=str(z)


fig=plt.figure(figsize=(20,8),dpi=160)
ax1=plt.subplot(111)
ax2 = ax1.twinx()
ax2.set_ylabel('Elevation (m)',fontsize=30)    
ax1.set_ylabel('Slant Depth (m)',fontsize=30)
ax1.set_ylim(y_slan_min,y_slan_max) # Modify this axis for elevation visualization - ft
#ax2.set_ylim(2.45,137.36) # Modify this axis for elevation visualization - ft
#ax2.set_ylim(0.746,41.86) # Modify this axis for elevation visualization - Metres
#ax1.set_xlim(0,.14)       # Modify this axis for temperature visualization
ax2.yaxis.set_tick_params(labelsize=30)
ax1.yaxis.set_tick_params(labelsize=30)
ax1.xaxis.set_tick_params(labelsize=30)

#plt.axhline(y=96, color='r', linestyle='-')   #Activate this line to plot a line at a specific elevation
#plt.axhline(y=86, color='r', linestyle='-')   #Activate this line to plot a line at a specific elevation
#plt.axhline(y=73, color='r', linestyle='-')   #Activate this line to plot a line at a specific elevation

'''
plt.title('Temperature profiles'+ 
          '\n Initial date ' + date_1 + ' Final Date ' + date_3 + " " 
          '\n' + i + " profiles at every " + z + " days - " + pca_removed +' SV removed' , fontsize=16)
'''

plt.title('Temperature profiles'+ 
          '\n Initial date ' + date_1 + ' Final Date ' + date_3 + " " 
          '\n' + i + " profiles at every " + z + " days - Offset : " + offset , fontsize=30)


plt.plot(a, elevations, color='black')

ax1.set_xlabel('Temperature profiles',fontsize=30)

#plt.savefig('Temperature profiles_'+date_1+'_'+ date_3 +'_'+ pca_removed +'sv_removed.png')
plt.savefig('Temperature profiles_'+date_1+'_'+ date_3 +'.png')

#plt.legend(loc='lower right')
plt.show()

#=========================Create DataFrame for TimeSeries 

a.to_csv('data_frame_prep_ts.csv')
df_new=pd.read_csv('data_frame_prep_ts.csv')
os.remove('data_frame_prep_ts.csv')

df_new_1=df_new.T
df_new_1=df_new_1.iloc[1:dates_final.shape[0]+1,:]
df_new_2=df_new_1.reset_index()
df_new_3=df_new_2.iloc[:,2:]

dates_final=pd.DataFrame(dates_final)

dat1 = pd.concat([dates_final, df_new_3], axis=1)



#========================================================  Secondary Axis
#========================================================
#========================================================
#========================================================



import os
from datetime import timedelta, date, datetime
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


#======================================================= Data Preparation

dates=dat1.iloc[:,0]
dates = pd.to_datetime(dates, format='%Y-%m-%d')

data_1=dat1.iloc[:,3]
data_2=dat1.iloc[:,4]

#=============================================   Ploting
#=============================================
fig, ax1 = plt.subplots(figsize=(20,10),dpi=160)

ax2 = ax1.twinx()
ax1.plot(dates, data_1)
ax2.plot(dates, data_2, color='r')

plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y'))  #'%Y-%m-%d'
plt.xticks(size=10)
plt.xticks(dates[::30])    # The selected number will divide the number of total dates, 
                           #and the result will be the amount of visible dates, eg. if 
                           #selected 20 and amount dates 130, 130/20 = 6.5, 
                           #there will be 7 visible dates selected

#plt.yticks(data_1[::1000])
#ax1.set_yticks(data_1[::500])
ax1.set_xlabel('Time' ,fontsize=30)
ax1.set_ylabel('Axis_1',fontsize=30)
ax2.set_ylabel('Axis_2',fontsize=30)

ax2.yaxis.set_tick_params(labelsize=30)
ax1.yaxis.set_tick_params(labelsize=30)
ax1.xaxis.set_tick_params(direction='inout',width=2,length=10,labelsize=30)
plt.title('Temperature profiles'+ 
          '\n Initial date ' + date_1 + ' Final Date ' + date_3 + " " 
          '\n' + i + " profiles at every " + z + " days - Offset : " + offset , fontsize=30)

plt.show()
plt.savefig('TS_plot_'+date_1+'_'+ date_3 +'.png')
