# -*- coding: utf-8 -*-
"""
Created on Wed Oct 18 20:43:38 2023

@author: emanu
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


#=================================================Data Selection
df=pd.read_csv('Temp_offset_MF_2020-03-12_to_2024-01-03_MAF_9.csv') # Data Selected for Lag Identification
ele=pd.read_csv('elevation_list_bh.csv')   # Elevation from DTS in borehole
air=pd.read_csv('Reference.csv')   # Temperature Reference

ele=np.array(ele)   #Data preparation - elevation
ele=ele[:,0]


new_frame=[]
#===========================================================Creation of Elevation-lag-correlation dataframe

for j in ele:
    
    #j=35.25

    ele_DTS_1=str(ele[0])  #Name of the column where the elevation is located , from Elevation_list
    ele_DTS_2=str(j)
    date_ini_DTS_1=str('2020-03-16')  # Initial date from Reference
    date_fin_DTS_1=str('2021-04-18')  # Final date reference
    
    anm_1=air[(air['Unnamed: 0'] >= date_ini_DTS_1) & (air['Unnamed: 0'] <= date_fin_DTS_1)]
    X=anm_1[ele_DTS_1]
    
    anm_2=df[(df['Unnamed: 0'] >= date_ini_DTS_1) & (df['Unnamed: 0'] <= '2024-01-02')]
    y_1=anm_2[ele_DTS_2]                                      # Modify this date as the end of the date
                                                               
    #=======================================================
    a=len(X) #Number of elements to get lag from
    
    p_1=X[0:a]
    p=[]
    lag_days=[]
    for i in range(0,150,1):  #Change thte number of top range to make the program work.
        pearson_c=(np.round(np.corrcoef(p_1,y_1[0+i:a+i]),7))   # increase number of decimals accordingly to avoid 
        pearson=pearson_c[0,1]                                   # repetition 
        p.append(pearson)
        lag_days.append(i)
    
    p=np.array(p)
    lag_days=np.array(lag_days)
    
    lag={'elevation':j,
        'Lag_days':lag_days,
         'Correlation':p}
    lag=pd.DataFrame(lag)
    
    e=max(p)
    max_lag=lag[(lag['Correlation'] == e)]
    max_lag=(max_lag)
    print(max_lag)
    new_frame.append(max_lag)
  
Lag_Correlation=pd.concat(new_frame)   #New Data frame




#=====================================================================================Lag Finder Automatic
x=Lag_Correlation['Lag_days']
y=Lag_Correlation['elevation']

fig=plt.figure(figsize=(4,8),dpi=160)
plt.plot(x, y, color = 'blue', linewidth=4)
plt.xlim(0,120)
plt.ylim(min(y),33)
plt.legend(loc='upper right')
#plt.ylabel('Borehole DTS Elevation (m)', fontsize=32)
plt.xlabel('Lag (days)', fontsize=28)
#plt.title('Mactaquac \n Before Grouting', fontsize=38)
plt.xticks(np.arange(min(x),152,50))
plt.yticks(np.arange(22,34,2))
#plt.savefig('lag_days.png')
plt.xticks(fontsize=28)
plt.yticks(fontsize=.1)
plt.show()



#================================================================================ Correlation vs elevation

x_1=Lag_Correlation['elevation']
y_1=Lag_Correlation['Correlation']

fig=plt.figure(figsize=(14,7),dpi=160)
plt.scatter(x, y_1, color = 'blue')
plt.xlim(max(y),min(y))
#plt.ylim(min(y_1),max(y_1))
plt.legend(loc='upper right')
plt.ylabel('Correlation \n Headpond Temp vs DTS Borehole', fontsize=15)
plt.xlabel('Borehole DTS elevation - m', fontsize=15)
#plt.title('Mactaquac Temperature Correlation \nTop Node / Zone of Interest \n'
#          'from '+ date_ini_DTS_1 + ' to '+ date_fin_DTS_1, fontsize=16)
plt.xticks(fontsize=15)
plt.yticks(fontsize=15)
#plt.savefig('Correlation_reference_Interestzone.png')
plt.show()

#================================================================================ Correlation r^2 vs elevation

r_2 = y_1**2

fig=plt.figure(figsize=(14,7),dpi=160)
plt.scatter(y, r_2, color = 'blue')
plt.xlim(max(y),min(y))
#plt.ylim(min(y_1),max(y_1))
plt.legend(loc='upper right')
plt.ylabel('Correlation r^2 \n Headpond Temp vs DTS Borehole', fontsize=15)
plt.xlabel('Borehole DTS elevation - m', fontsize=20)
plt.title('Mactaquac Temperature Correlation \n Top Node / Zone of Interest \n'
          'from '+ date_ini_DTS_1 + ' to '+ date_fin_DTS_1, fontsize=20)
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
plt.savefig('Correlation_reference_Interestzone_r2.png')
plt.show()

#=====================================================================================Save to csv file
#Lag_Correlation.to_csv('lag_correlation_' + date_ini_DTS_1 + ' to '+ date_fin_DTS_1+'.csv')