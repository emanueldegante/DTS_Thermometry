# -*- coding: utf-8 -*-
"""
Created on Mon Jul  8 21:16:00 2024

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

df = pd.read_csv('DTS_daily_Total_Interpolated_m.csv')

df_ele = df.iloc[:, 1:]
r = df_ele.columns.tolist()
r = np.array(r)
elevations = np.float64(r)

# ==================================Elevation as Array
date_1=str('2014-01-01')         # date_1=str('2017-08-26 1:00')   for hourly samppling rate
date_2=str(date_1)


x=4047  # Range of Dates to analyze
z=14    # Every other sample rate
j=.2   # offset
jj=.2  # offset


# ===================================
temp_ave = pd.DataFrame(elevations)

d = []
d = pd.DataFrame(d)

dates_final = []

for i in range(0, x+1, z):
    # print(i)

    # (date_2, "%Y-%m-%d %H:%M")   for hourly sampling rate
    date_3 = datetime.strptime(date_2, "%Y-%m-%d")
    date_3 = date_3 + timedelta(days=i)  # date_3 = date_3 + timedelta(hours=i)
    # date_3.strftime('%Y-%m-%d %H:%M')   for hourly sampling rate
    date_3 = date_3.strftime("%Y-%m-%d")

    norm_1 = df[(df['Unnamed: 0'] == date_3)]

    norm_1.reset_index(inplace=True, drop=True)

    columns = (norm_1.shape[1])
    norm_1 = norm_1.iloc[:, 1:columns]
    norm_1 = np.transpose(norm_1)

    norm_1 = np.array(norm_1)
    
    if np.isnan(i):
        continue

    norm_1 = norm_1.reshape(-1)

    # Function to calculate gradient, and deltax is in metres
    temp_grad = (np.diff(norm_1))/.146
    d = {i: temp_grad}
    temp_grad = pd.DataFrame(data=d)

    temp_ave = pd.concat([temp_ave, temp_grad], axis=1)

    dates_final.append(date_3)

dates_final = np.array(dates_final)
# ==========================================SVD Calculation
A = temp_ave.iloc[:-1, 1:]                # Array to Analze
B=np.array(A)

# =============================================SVD Application - Removing PCA
# =============================================SVD Application - Removing PCA
# =============================================SVD Application - Removing PCA

# Option 2 Closes
med_fil_calc = A
med_fil_calc_t = np.transpose(med_fil_calc)
med_fil_a = []

for a in med_fil_calc_t:
    
    med_fil = np.nanmedian(med_fil_calc_t[a])
    #if np.isnan(a):
     #   continue
    med_fil_a.append(med_fil)
    print(med_fil, a)
med_fil_a = np.array(med_fil_a)

# ====================Data set with offset


# kl=B

kl=np.nan
kl = B-med_fil_a[:, None]
# ======== Create new data frame with offset
# offset


# i=tt
x = (kl.shape)[1]
# dates=kl.columns
kl = pd.DataFrame(kl)
a = kl.iloc[:, 1]
a = pd.DataFrame(a)

# i=1
for i in range(x):

    kl_div = kl.iloc[:, i]+j
    kl_div = np.float64(kl_div)
    kl_div = pd.DataFrame(kl_div)
    a = pd.concat([a, kl_div], axis=1)
    j = j+jj
    print(i+1, kl_div)

y_slan_min = (50.0684-(1.19585*elevations[-1]))
y_slan_max = (50.0684-(1.19585*elevations[0]))
offset = str(jj)
# ================================  Plotting options
i = str(i)
z = str(z)

fig = plt.figure(figsize=(20, 10), dpi=160)
ax1 = plt.subplot(111)
ax2 = ax1.twinx()
ax2.set_ylabel('Elevation (m)', fontsize=30)
ax1.set_ylabel('Slant Depth (m)', fontsize=30)
# Modify this axis for elevation visualization - ft
ax1.set_ylim(y_slan_min, y_slan_max)
# ax2.set_ylim(2.45,137.36) # Modify this axis for elevation visualization - ft
# ax2.set_ylim(0.746,41.86) # Modify this axis for elevation visualization - Metres
# ax1.set_xlim(0,.14)       # Modify this axis for temperature visualization
ax2.yaxis.set_tick_params(labelsize=30)
ax1.yaxis.set_tick_params(labelsize=30)
ax1.xaxis.set_tick_params(labelsize=30)

plt.title('Temperature Gradient profiles - Median Filter' +
          '\n Initial date ' + date_1 + ' Final Date ' + date_3 + " "
          '\n' + i + " profiles at every " + z + " days - Offset : " + offset, fontsize=30)


plt.plot(a[:], elevations[1:], color='black')

ax1.set_xlabel('Temperature Gradient profiles', fontsize=30)
#plt.legend(loc='lower right')

plt.savefig('Temperature Gradient_MF'+date_1+'_' + date_3 + '.png')


# =================================================DataSet_Creation

kl = np.array(kl)
data_frame_kl_mf = pd.DataFrame(data=kl, index=elevations[1:], columns=dates_final)


data_frame_kl_mf = np.transpose(data_frame_kl_mf)
data_frame_kl_mf.to_csv('Temp_offset_MF_'+ date_1 + '_to_' + date_3 +'.csv')
