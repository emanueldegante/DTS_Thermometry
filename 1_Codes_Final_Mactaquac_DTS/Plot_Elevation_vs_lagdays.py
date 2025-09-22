# -*- coding: utf-8 -*-
"""
Created on Mon Jan 27 13:16:23 2025

@author: emanu
"""


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


#=================================================Data Selection
df=pd.read_csv('lag_correlation_Modifiable.csv')
ele=df['elevation']
lag=df['Lag_days']
smooth=df['Manual']

#=========================================================================  Lag_days

fig=plt.figure(figsize=(12,6),dpi=130)
plt.plot(lag, ele, color = 'blue', linewidth=3)


plt.ylim(min(ele),max(ele))
plt.xlim(0,161)   # modify manualy

plt.legend(loc='upper right')
plt.ylabel('Borehole DTS Elevation  (m)', fontsize=20)
plt.xlabel('Lag (days)', fontsize=20)
plt.title('Mactaquac \n After Grouting', fontsize=30)
plt.xticks(fontsize=25)
plt.xticks(np.arange(0,160,20))      # modify Manualy
plt.yticks(np.arange(24,34,2))            # Modify Manualy
#plt.savefig('lag_days.png')
plt.xticks(fontsize=27)
plt.yticks(fontsize=27)
plt.show()

'''


#=====================================================================  Amplitude Calculation

df=pd.read_csv('amp_calculations.csv')


ele=df['elevation']
amp=df['amplitud']

fig=plt.figure(figsize=(5,10),dpi=140)
plt.plot(amp, ele, color = 'blue', linewidth=3)
#plt.ylim(max(y),min(y))
plt.xlim(0,1)   # modify manualy
plt.legend(loc='upper right')
plt.ylabel('Borehole DTS Elevation - m', fontsize=25)
plt.xlabel('Amplitud C/m', fontsize=25)
plt.title('Mactaquac \n Before Grouting', fontsize=30)
plt.xticks(fontsize=25)
plt.xticks(np.arange(0,1.1,0.2))      # modify Manualy
plt.yticks(np.arange(20,34,2))            # Modify Manualy
#plt.savefig('lag_days.png')
plt.xticks(fontsize=27)
plt.yticks(fontsize=27)
plt.show()



'''


#=========================================================================  Elevation_Scaling Factor


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


fig=plt.figure(figsize=(5,10),dpi=140)
plt.plot(lag, ele, color = 'blue', linewidth=3)

#plt.ylim(max(y),min(y))
plt.xlim(0,122)   # modify manualy

plt.legend(loc='upper right')
plt.ylabel('Borehole DTS Elevation  (m)', fontsize=20)
plt.xlabel('Scaling Factor', fontsize=25)
plt.title('Mactaquac \n After Grouting', fontsize=30)
plt.xticks(fontsize=25)
plt.xticks(np.arange(0,121,30))      # modify Manualy
plt.yticks(np.arange(20,34,2))            # Modify Manualy
#plt.savefig('lag_days.png')
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
plt.show()



#====================================================== Smoothed Versions

#=================================================Data Selection    Lag - Days
df=pd.read_csv('lag_correlation_Modifiable.csv')
ele=df['elevation']
lag=df['Lag_days']
smooth=df['Manual']



fig=plt.figure(figsize=(12,6),dpi=130)
plt.plot(lag, ele,'o-', color = 'blue', linewidth=3)
plt.plot(smooth,ele, 's-', color = 'red', linewidth=3)

plt.ylim(min(ele),max(ele))
plt.xlim(0,161)   # modify manualy

plt.legend(loc='upper right')
plt.ylabel('Borehole DTS Elevation (m)', fontsize=20)
plt.xlabel('Lag (days)', fontsize=20)
#plt.title('Mactaquac \n After Grouting', fontsize=30)
plt.xticks(fontsize=25)
plt.xticks(np.arange(0,160,20))      # modify Manualy
plt.yticks(np.arange(24,34,2))            # Modify Manualy
#plt.savefig('lag_days.png')
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
plt.legend(["Calculated", "Smoothed"], fontsize="20", loc ="upper right")
plt.show()


#=================================================Data Selection    Scaling-Factor

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_csv('Scaling_factor_modifiable.csv')
ele=df['Unnamed: 0']
lag=df['0']
smooth=df['Manualy Modified']



fig=plt.figure(figsize=(12,6),dpi=130)
plt.plot(smooth, ele,'o-', color = 'blue', linewidth=3)
plt.plot(lag,ele, 's-', color = 'red', linewidth=3)

plt.ylim(min(ele),max(ele))
plt.xlim(0,101)   # modify manualy

plt.legend(loc='upper right')
plt.ylabel('Borehole DTS Elevation (m)', fontsize=20)
plt.xlabel('Scaling factor', fontsize=20)
#plt.title('Mactaquac \n After Grouting', fontsize=30)
plt.xticks(fontsize=20)
plt.xticks(np.arange(0,101,20))      # modify Manualy
plt.yticks(np.arange(24,34,2))            # Modify Manualy
#plt.savefig('lag_days.png')
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
plt.legend(["Calculated", "Smoothed"], fontsize="20", loc ="lower right")
plt.show()