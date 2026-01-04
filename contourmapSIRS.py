# -*- coding: utf-8 -*-
"""
Created on Fri Mar  3 15:48:15 2023

@author: Ruby
"""

import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import math
import random
import sys
import scipy
import matplotlib as mpl


from SIRS import *
values = np.zeros((21, 21))

#if simulation doesn't change, set infection fraction to 0

p3 = 0.0
for i in range(21):
    p1 = 0.0
    for j in range(21):
        
        #print(p3)
        vals = np.array(run_code(50, 1000, p1, 0.5, p3, 2, 0))
       # print(vals)
        avg_vals = vals/ 2500
        avg = np.average(avg_vals)
       # print(avg)
        #average the run_code values to get an avg and put into values
        values[i, j] = avg
        p1 += 0.05
    p3 += 0.05
    
plt.imshow(values, cmap='plasma', origin='lower', extent=[0.0, 1.0, 0.0, 1.0])
#plt.xlim(0.75, 1)
#plt.ylim(0.75, 1)
plt.colorbar(orientation='vertical')
  
plt.savefig('phase diagram2.png')  
    
