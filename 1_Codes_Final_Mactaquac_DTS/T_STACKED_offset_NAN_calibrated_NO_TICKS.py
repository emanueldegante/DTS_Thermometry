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

df=pd.read_csv('1DATA_PROCESSED_DBM_2020_2025.csv')
#df=pd.read_csv('Data_set_Filtered.csv')

df_ele=df.iloc[:,1:]
r=df_ele.columns.tolist()
r=np.array(r)
elevations=np.float64(r)

#==================================Elevation as Array
date_1=str('2024-01-15')         # date_1=str('2017-08-26 1:00')   for hourly samppling rate
date_2=str(date_1)


x=350  # Range of Dates to analyze
z=30   # Every other sample rate
j=2   # offset
jj=j  # offset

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

a=a.iloc[:,1:]
days=str(dates_final.shape[0])
aa = a.apply(lambda lst: [sum(lst)])
total_nans=np.count_nonzero(np.isnan(aa))
valid_pro=str(int(days)-total_nans)



y_slan_min=(50.0684-(1.19585*elevations[-1]))
y_slan_max=(50.0684-(1.19585*elevations[0]))
offset=str(jj)
#================================  Plotting options
i=str(i)
z=str(z)


fig=plt.figure(figsize=(20,6),dpi=130)
ax1=plt.subplot(111)
ax2 = ax1.twinx()
#ax2.set_ylabel('Elevation (m)',fontsize=30)    
#ax1.set_ylabel('Slant Depth (m)',fontsize=30)
ax1.set_ylim(y_slan_min,y_slan_max) # Modify this axis for elevation visualization - ft
#ax2.set_ylim(2.45,137.36) # Modify this axis for elevation visualization - ft
#ax2.set_ylim(0.746,41.86) # Modify this axis for elevation visualization - Metres
#ax2.set_yticks(np.arange(20, 35, 5 ))
ax1.set_xlim(8,34)       # Modify this axis for temperature visualization
ax2.yaxis.set_tick_params(labelsize=35)
ax1.yaxis.set_tick_params(labelsize=30)
ax1.xaxis.set_tick_params(labelsize=30)

#plt.axhline(y=96, color='r', linestyle='-')   #Activate this line to plot a line at a specific elevation
#plt.axhline(y=86, color='r', linestyle='-')   #Activate this line to plot a line at a specific elevation
#plt.axhline(y=73, color='r', linestyle='-')   #Activate this line to plot a line at a specific elevation

'''
plt.title('Temperature profiles'+ 
          '\n Initial date ' + date_1 + ' Final Date ' + date_3 + " " 
          '\n' + i + " profiles at every " + z + " days - " + pca_removed +' SV removed' , fontsize=16)


plt.title('Temperature profiles'+ 
          '\n Initial date ' + date_1 + ' Final Date ' + date_3 + " " 
          '\n' + valid_pro + " profiles at every " + z + " days - Offset : " + offset , fontsize=30)
'''


#ax1.set_xticklabels([])
#ax1.set_xticks([])

ax1.set_yticklabels([])
ax1.set_yticks([])

#ax2.set_yticklabels([])
#ax2.set_yticks([])

plt.plot(a, elevations, color='black', linewidth=4)

ax1.set_xlabel('Temperature plus offset (°C)',fontsize=30)

#plt.savefig('Temperature profiles_'+date_1+'_'+ date_3 +'_'+ pca_removed +'sv_removed.png')
#plt.savefig('Temperature profiles_'+date_1+'_'+ date_3 +'.png')

#plt.legend(loc='lower right')
plt.show()




