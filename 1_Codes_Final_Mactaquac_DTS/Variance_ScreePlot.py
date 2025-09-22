# -*- coding: utf-8 -*-
"""
Created on Sat Dec  7 22:44:26 2024

@author: emanu
"""


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import PercentFormatter

df=pd.read_csv('Cumulative_variance_eigenvalue.csv')
num_ele=5


s=df.iloc[:,1:]
b=np.array(s)
c=np.array(list(range(0, len(s)))) 
y=np.cumsum(b)


plt.figure(figsize=[12,6], dpi=130)
plt.plot(c,y, label="Cumulative variance")
plt.legend(loc=7)

plt.ylabel('Cumulative Explained variance')
plt.xlabel('Principal components')
#plt.title('Cumulative explained variance explained by the components')

x=len(b)
lis_x=np.array(list(range(1,num_ele+1)))
lis_y=b[0:num_ele]
lis_y=(np.array(lis_y).reshape(-1))

sns.barplot(x=lis_x,
            y=lis_y, color="dodgerblue")
plt.xlabel('Principal Component', fontsize=20)
plt.ylabel('Variance Explained', fontsize=20)
plt.xticks(fontsize=18)
plt.yticks(fontsize=18)
plt.legend(fontsize=18)

plt.tick_params(axis='both', which='major', length=7)

# after plotting the data, format the labels
current_values = plt.gca().get_yticks()
# using format string '{:.0f}' here but you can choose others
plt.gca().set_yticklabels(['{:,.0%}'.format(x) for x in current_values])

plt.tight_layout()





