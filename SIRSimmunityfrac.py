# -*- coding: utf-8 -*-
"""
Created on Thu Mar  9 16:22:18 2023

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
p1 = p2 = p3 = 0.5
inf_frac = []
imm_frac = []
imm = 0.0
for i in range(21):
    vals = np.array(run_code(50, 1000, p1, p2, p3, 2, imm))
    avg_vals = vals/ 2500
    avg = np.average(avg_vals)
    inf_frac.append(avg)
    imm_frac.append(imm)
    imm += 0.05
    
plt.figure()
plt.title("Plot of average fraction of infection against immunity fraction - p1=p2=p3=0.5")
plt.plot(imm_frac, inf_frac)
plt.ylabel("average fraction of infection")
plt.xlabel("immunity fraction")
plt.show()
    