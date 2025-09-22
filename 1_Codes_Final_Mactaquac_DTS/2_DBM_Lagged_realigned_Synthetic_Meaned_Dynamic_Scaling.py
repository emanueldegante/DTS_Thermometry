# -*- coding: utf-8 -*-
"""
Created on Wed Oct 18 20:08:57 2023

@author: emanu
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import timedelta, date, datetime
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
#from sklearn.feature_selection import r_regression
from sklearn.decomposition import PCA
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

#=================================================Data Selection
df=pd.read_csv('Data_set_Filtered_9_MAF.csv')
Lag_Correlation=pd.read_csv('lag_correlation_regression.csv')   # Smoothed
air=pd.read_csv('Reference.csv')


'''
a_3=pd.read_csv('Scaling_factor_pol_regression.csv')     #Activate when smoothed scaling factor is desired
a_3=np.array(a_3.iloc[:,1])                              # deactivate line 276
'''

ele_list=np.array(Lag_Correlation['elevation'])

df_3=df

principal_component=1
pca_removed=principal_component

folder=str(principal_component)  #folder To save file generated
os.mkdir('SV_'+folder)

a=[]
a=pd.DataFrame(a)

aa=[]
aa=pd.DataFrame(aa)
for elevation in ele_list:
    
    #elevation=float(elevation)   #Only use when using DTS Borehole
    #ele_DTS_1=str(130.28)        #Only use when using DTS Borehole
    ele_DTS_1=str(ele_list[0])       # String name of the base file we want to correlate wich
    
    ele_DTS_2=str(elevation)
    date_ini_DTS_1=str('2020-03-17')
    date_fin_DTS_1=str('2025-08-08')    #Latest date in dataset
    
    lag_days=(int(Lag_Correlation.loc[Lag_Correlation['elevation'] == elevation, 'Lag_days']))
    
    date_ini_DTS_2_b=str(date_ini_DTS_1)
    date_fin_DTS_2_b=str(date_fin_DTS_1)
    
    date_ini_DTS_2 = datetime.strptime(date_ini_DTS_2_b, "%Y-%m-%d")
    date_ini_DTS_2 = date_ini_DTS_2 + timedelta(days=lag_days)
    date_ini_DTS_2 = date_ini_DTS_2.strftime('%Y-%m-%d')
    
    date_fin_DTS_2 = datetime.strptime(date_fin_DTS_2_b, "%Y-%m-%d")
    date_fin_DTS_2 = date_fin_DTS_2 + timedelta(days=lag_days)
    date_fin_DTS_2 = date_fin_DTS_2.strftime('%Y-%m-%d')

    
    #anm_1=df[(df['Unnamed: 0'] >= date_ini_DTS_1) & (df['Unnamed: 0'] <= date_fin_DTS_1)]  # Only use when using DTS borehole
    anm_1=air[(air['Unnamed: 0'] >= date_ini_DTS_1) & (air['Unnamed: 0'] <= date_fin_DTS_1)] #Air database
    X=anm_1[ele_DTS_1]
    X.reset_index(inplace=True, drop=True)
    
    anm_2=df[(df['Unnamed: 0'] >= date_ini_DTS_2) & (df['Unnamed: 0'] <= date_fin_DTS_2)]#Laf from Top
    y=anm_2[ele_DTS_2]
    y.reset_index(inplace=True, drop=True)
    
    x_axis=np.arange(1,len(y)+1,1)
    
    #ele_DTS_m_1=(float(ele_DTS_1))*.3048                 #Conversion from feet to metres
    #ele_DTS_m_1=str(np.around(ele_DTS_m_1,decimals=2))   # Only use ele_DTS_m_1 when using array from DTS borehole
    ele_DTS_m_2=(float(ele_DTS_2))                     #Conversion from feet to metres
    ele_DTS_m_2=str(np.around(ele_DTS_m_2,decimals=2))
    
    y=np.float64(y)
    
    d={elevation:y}
    d=pd.DataFrame(data=d)
    a = pd.concat([a,d], axis=1)
    

aa=anm_2.iloc[:,1:]  # Change this range based on the depths of interests
aa.reset_index(inplace=True, drop=True)
#Plot DataFrame Unlagged
fig=plt.figure(figsize=(12,6), dpi=160)
plt.plot(aa)
plt.title('Temperature Profiles', fontsize=15)
plt.ylabel('Temperature - C', fontsize=15)
plt.xlabel('Days', fontsize=15)
plt.xticks(fontsize=15)
plt.yticks(fontsize=15)
plt.savefig('SV_'+ folder +'/' + 'Temperature Profiles.png')
plt.show()


#Plot new Data Frame
max_lag=max(Lag_Correlation.iloc[:,2])
aligned=a.iloc[:-(max_lag+1),:]

fig=plt.figure(figsize=(12,6), dpi=160)
plt.plot(aligned)
plt.title('Temperature Profiles without Lag', fontsize=15)
plt.ylabel('Temperature - C', fontsize=15)
plt.xlabel('Days', fontsize=15)
plt.xticks(fontsize=15)
plt.yticks(fontsize=15)
plt.savefig('SV_'+ folder +'/' + 'Temperature Profiles without lag.png')
plt.show()


fig=plt.figure(figsize=(12,6), dpi=160)
plt.plot(-aligned)
plt.title('Temperature Profiles without Lag negative', fontsize=15)
plt.ylabel('Temperature - C', fontsize=15)
plt.xlabel('Days', fontsize=15)
plt.xticks(fontsize=15)
plt.yticks(fontsize=15)
plt.savefig('SV_'+ folder +'/' + 'Temperature Profiles without lag negative.png')
plt.show()


aligned_neg=aligned
aligned_neg=pd.DataFrame(data=aligned_neg)
aligned_neg.to_csv('SV_'+ folder +'/' +'aligned_neg.csv')

aligned=aligned
aligned=pd.DataFrame(data=aligned)
aligned.to_csv('SV_'+ folder +'/' +'aligned.csv')






#==================================================>
#==================================================>Substracting "Mean" to make
#==================================================>Zero Mean)
#==================================================>Start




means=[]
for j in range(0,(aligned.shape[1]),1):
    selected_array=aligned.iloc[:365,j]
    mean_value=np.mean(selected_array)
    means.append(mean_value)

means=np.array(means)
aligned=np.array(aligned)

mean_df=pd.DataFrame(data=means)
mean_df.to_csv('SV_'+ folder +'/' + 'mean_per_node.csv')


demeaned=[]
demeaned=pd.DataFrame(demeaned)
for j in range(0,aligned.shape[1],1):
    means_substracted=aligned[:,j]-means[j]
    means_substracted=pd.DataFrame(means_substracted)
    demeaned=pd.concat([demeaned, means_substracted], axis=1)




aligned=demeaned


fig=plt.figure(figsize=(12,6), dpi=160)
plt.plot(aligned)
plt.title('Temperature Profiles without Lag and Mean = 0', fontsize=15)
plt.ylabel('Temperature - C', fontsize=15)
plt.xlabel('Days', fontsize=15)
plt.xticks(fontsize=15)
plt.yticks(fontsize=15)
plt.savefig('SV_'+ folder +'/' + 'Temperature Profiles without lag.png')
plt.show()

preproces_neg=-aligned
preproces_neg=pd.DataFrame(data=preproces_neg)
preproces_neg.to_csv('SV_'+ folder +'/' +'aligned_zero_mean_neg.csv')

preproces=aligned
preproces=pd.DataFrame(data=preproces)
preproces.to_csv('SV_'+ folder +'/' +'aligned_zero_mean.csv')

#==================================================>
#==================================================>Substracting "Mean" to make
#==================================================>Zero Mean)
#==================================================>Close


#========================================================SVD Analysis

A=aligned                            # Array to Analze
U, s, VT = svd(A)                    # Singular Value Decomposition
V_t=VT
diagonal=diag(s)                     # Diagonal for Singular Vector Calculation
num_comp=diagonal.shape[0]           # Number of Singular Values


#================================ Plot  cumulative explained variance explained by the components
b=s/(sum(s))
c=np.array(list(range(0, len(s)))) 
y=np.cumsum(b)


plt.figure(figsize=[12,6], dpi=130)
plt.plot(c,y, label="Cumulative Variance")
plt.legend(loc='center right')
plt.ylabel('Cumulative Explained variance')
plt.xlabel('Principal components')
plt.title('Cumulative explained variance explained by the components')

x=len(b)
sns.barplot(x=list(range(1,x+1)),
            y=b, color="dodgerblue")
plt.xlabel('Principal Components', fontsize=16)
plt.ylabel('Variance Explained', fontsize=16)
plt.savefig('SV_'+ folder +'/' + 'Singular_vector_Variance_Explained.png')
plt.tight_layout()


b=pd.DataFrame(b)
b.to_csv('SV_'+ folder +'/' + 'cumulative_variance_eigenvalue.csv')



#=============================================SVD Application - Removing 1st Principal Component

principal_component=int(principal_component)
c_a=principal_component-1

a_1=U[:,c_a]

a_2=s[c_a]

a_3=V_t[c_a,:]

a_t=a_2*(np.outer(a_1,a_3))

A_t=A-a_t

df_restored=A_t
#This one is using SVD Analysis

#KL Transform
Ut=np.transpose(U)
Y=np.matmul(Ut,A)



Y1=a_3*a_2

a_1=pd.DataFrame(data=a_1)
s=pd.DataFrame(data=s)
a_3=pd.DataFrame(data=a_3)
U=pd.DataFrame(data=U)
s=pd.DataFrame(data=s)
V_t=pd.DataFrame(data=V_t)
Y1=pd.DataFrame(Y1)
Y=pd.DataFrame(Y)

U_1=U.iloc[:,0]

U.to_csv('SV_'+ folder +'/' +'PC_Matrix.csv')
U_1.to_csv('SV_'+ folder +'/' +'PC_Matrix.csv')
s.to_csv('SV_'+ folder +'/' +'SVD_Eigenvalues.csv')
V_t.to_csv('SV_'+ folder +'/' +'SVD_V.csv')
Y.to_csv('SV_'+ folder +'/' +'Y.csv')
Y1.to_csv('SV_'+ folder +'/' +'Y1.csv')
a_1.to_csv('SV_'+ folder +'/' +'PC_1.csv')
s.to_csv('SV_'+ folder +'/' +'s_1.csv')
a_3.to_csv('SV_'+ folder +'/' +'VT_1.csv')
U_1.to_csv('SV_'+ folder +'/' +'U_1.csv')

a_t=pd.DataFrame(data=a_t)
a_t.to_csv('SV_'+folder+'/'+'Matrix_Seasonal_Component.csv')

'''
a_3=pd.DataFrame(data=a_3, index=ele_list)
a_3.to_csv('SV_'+folder+'/Scaling_factor.csv')
a_3=np.array(a_3)
'''

Y1=np.array(Y1)

#Scaling Factor
plt.figure(figsize=[12,6], dpi=130)
plt.plot(Y1,ele_list)
plt.xlim(min(Y1), max(Y1)) 
plt.title(' Scaling factor vs elevation')
plt.xlabel('Elevation - m')
plt.ylabel('Scaling factor')
plt.savefig('SV_'+ folder +'/' +'scaling_factor.png')
plt.show()



# Create figure and plot the values restored using 1 principal component
pca_removed=str(pca_removed)
fig=plt.figure(figsize=(12,6), dpi=160)
plt.plot(df_restored)
plt.title('Data Aligned and reconstructed with ' + pca_removed + ' Principal Component Removed')
plt.xlabel('Time - Days')
plt.ylabel('Temperature - C')
plt.ylim(-8, 8)
plt.savefig('SV_'+ folder +'/' + 'Data Aligned and reconstructed with ' + pca_removed + ' Principal Component.png')
plt.show()

df_restored=pd.DataFrame(data=df_restored)
df_restored.to_csv('SV_'+folder+'/SS_Removed_from_Aligned_TS.csv')

#Seasonal Component

fig=plt.figure(figsize=(12,6), dpi=160)
plt.plot(-a_t)
plt.title('Seasonal Component Optimal Alignment')
plt.xlabel('Time - Days')
plt.ylabel('Temperature - C')
plt.savefig('SV_'+ folder +'/' + 'SS_Plotted_Aligned.png')
plt.show()

#============= Reconstruction of Residuals
#=============
#=============
#=============


df_reconstructed=pd.DataFrame(df_restored)



#============================================Option A, Each Mean Value (Dynamic Mean)
meaned=[]
meaned=pd.DataFrame(meaned)
for j in range(0,aligned.shape[1],1):
    means_added=df_reconstructed.iloc[:,j] + means[j]
    means_added=pd.DataFrame(means_added)
    meaned=pd.concat([meaned, means_added], axis=1)
    
'''  

#===========================================Option B, Mean of Means Values (One Mean)
means=np.mean(means)
meaned=[]
meaned=pd.DataFrame(meaned)
for j in range(0,aligned.shape[1],1):
    means_added=df_reconstructed.iloc[:,j] + means
    means_added=pd.DataFrame(means_added)
    meaned=pd.concat([meaned, means_added], axis=1)
    
'''
                                      #====================>
df_restored=meaned                    #====================>
                                      #====================>


# Create figure and plot space
fig=plt.figure(figsize=(12,6), dpi=160)
plt.plot(df_reconstructed)
plt.title('Residuals')
plt.xlabel('Time - Days')
plt.ylabel('Temperature - C')
plt.savefig('SV_'+ folder +'/' + 'Residuals' + '.png')
plt.show()

df_reconstructed=pd.DataFrame(data=df_reconstructed)
df_reconstructed.to_csv('SV_'+folder+'/Residual.csv')

# Create figure and plot space
fig=plt.figure(figsize=(12,6), dpi=160)
plt.plot(df_restored)
plt.title('Residuals')
plt.xlabel('Time - Days')
plt.ylabel('Temperature - C')
plt.savefig('SV_'+ folder +'/' + 'Residuals_mean_reapplied' + '.png')
plt.show()



df_restored=pd.DataFrame(data=df_restored)
df_restored.to_csv('SV_'+folder+'/Residual_mean_applied.csv')

#===============DF recalibrated - Realign

'''
#---- Option 1. Analysis of Residuals then realigned
df_recalibrated=np.array(df_reconstructed)
df_recalibrated=pd.DataFrame(data=df_recalibrated, columns=ele_list)
'''

#---- Option 2, Data shifted with Lag, and then Realigned
df_recalibrated=np.array(df_restored)
df_recalibrated=pd.DataFrame(data=df_recalibrated, columns=ele_list)



b=[]
b=pd.DataFrame(b)
for elevation in ele_list:
    
    lag_days=abs(int(Lag_Correlation.loc[Lag_Correlation['elevation'] == elevation, 'Lag_days']))
    array=np.array(df_recalibrated[elevation])
    conc_1=(np.full(lag_days, 1))
    array=np.append(conc_1,array, axis=0)
    
    last=int(Lag_Correlation['Lag_days'][-1:])
    diff_lag=abs(last-lag_days)
    conc_2=(np.full(diff_lag,1))
    
    array=np.append(array,conc_2,axis=0)
    
    d={elevation:array}
    d=pd.DataFrame(data=d)
    b = pd.concat([b,d], axis=1)
    
b=b.replace(1,np.nan)
    
principal_component=str(principal_component)

#b=b[:875,:]
#=========================================Final dataframe creation, Index time, 
len_days=len(meaned)

date_fin_DTS_3=date_ini_DTS_1

date_fin_DTS_3 = datetime.strptime(date_fin_DTS_3, "%Y-%m-%d")
date_fin_DTS_3 = date_fin_DTS_3 + timedelta(days=(lag_days+len_days))
date_fin_DTS_3 = date_fin_DTS_3.strftime('%Y-%m-%d')


anm_3=df_3[(df_3['Unnamed: 0'] >= date_ini_DTS_1) & (df_3['Unnamed: 0'] < date_fin_DTS_3)]
time=anm_3['Unnamed: 0']
b=np.array(b)
b=pd.DataFrame(b, columns=ele_list, index=time)
final=b.iloc[lag_days:len_days,:]
final.reset_index(inplace=True, drop=True)

b.to_csv('SV_'+ folder +'/' + principal_component+ 'DATA_PROCESSED_KL_TRANSFORM.csv')
#final.to_csv('SV_'+ folder +'/' + principal_component+ 'DATA_PROCESSED_KL_TRANSFORM.csv')



base=np.arange(0,b.shape[0])
fig=plt.figure(figsize=(12,6), dpi=160)
plt.plot(base,b)
plt.title('DATA_PROCESSED_KL_TRANSFROM_REALIGNED_RAW', size=20)
plt.xlabel('Time - Days', size=20)
plt.ylabel('Temperature - C', size=20)
plt.yticks(size=15)
plt.xticks(size=15)
plt.savefig('SV_'+ folder +'/' + 'DATA_PROCESSED_KL_TRANSFROM_REALIGNED_RAW.png')
plt.show()


#=====================================================
#=====================================================



