# -*- coding: utf-8 -*-
"""
Created on Thu Mar  9 18:25:34 2023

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

p2 = p3 = 0.5

 #-0.2
p1_list = np.arange(0.2, 0.51, 0.01)   # np arange this instead and index it?
var_list = np.zeros((5, 31))
for i in range(5):
    print(i)
    for j in range(31): #31
        p1 = p1_list[j]
        vals = np.array(run_code(50, 1000, p1, p2, p3, 2, 0))
        #print(vals)
        vals_square = vals**2
        #print(vals_square)
        numerator = np.average(vals_square) - (np.average(vals))**2
        print(numerator)
        var_list[i, j] = (numerator/2500)
        

var = []
std = []
for i in range(31):
    var.append(np.average(var_list[:,i]))
    std.append(np.std(var_list[:, i]))
        
        
    
    
   # vals = np.array(run_code(50, 1000, p1, p2, p3, 2, 0))
 # 
  #  avg_vals = vals/ 2500
   # avg = np.average(avg_vals)
   
#for j in range 10: loop over steps above getting variance values, average those and write mean and std dev to list to get values and errors
plt.figure()
plt.title("Plot of variance of number of infected sites against probability of infection")
plt.errorbar(p1_list, var, yerr=std)
plt.ylabel("variance")
plt.xlabel("p1 - probability of infection")
plt.show()


with open("SIRSvariance.txt", "w") as f:
    for i in range(len(var)):
        var_ = str(var[i])
        var_ = var_.strip("[]")
        var_ = var_.replace(",", "")
        f.write(var_ + "\n")
    