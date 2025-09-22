# -*- coding: utf-8 -*-
"""
Created on Sun Jun 22 11:55:35 2025

@author: emanu
"""


import numpy as np
from scipy.signal import butter, lfilter, freqz
import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv('DTS_daily_Total_Interpolated_Postgrouting_2020_2025.csv')
window_len=10

data=df.iloc[:,1:]
data=np.array(data)

#==============================Elevation as array
df_ele=df.iloc[:,1:]
ele=df_ele.columns.tolist()
ele=np.array(ele)
ele=np.float64(ele)

#==========Time as X axis
df['Unnamed: 0'] = pd.to_datetime(df['Unnamed: 0'], format='%Y-%m-%d')
x=df['Unnamed: 0']
X=pd.DataFrame(x)

#==========Rolling windows moving average
r=pd.DataFrame(data)
r = r.rolling(window=window_len, center=True).mean()

#======================New Data Frame Creation
data_filt=np.array(r)
data_filt=pd.DataFrame(data=data_filt,columns=ele)
window_data=int(window_len/2)
new_df=pd.concat((X,data_filt),axis=1)
new_df_final=new_df.iloc[window_data:-(window_data-1),:]

#==========Plot for Comparison

fig=plt.figure(figsize=(10,5),dpi=160)
plt.plot(data[:,6],  label='Original' , color='blue')
plt.plot(new_df_final.iloc[:,6] ,   label='Filtered'   , color='red')
plt.legend(loc='lower right')
plt.ylabel('Temperature - C')
plt.xlabel('Time')
plt.title('Temperature_DTS_Borehole', fontsize=18)
plt.savefig('Temperature_filtered_sample.png')
plt.show()

#======================= Saving new Data Frame


#new_df_final.to_csv('Data_set_Filtered_9_MAF.csv')