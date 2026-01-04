# -*- coding: utf-8 -*-
"""
Created on Fri Feb 10 16:13:03 2023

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


##########
# PARAMS
##########

##ABSORBING
#p1 -> 0.3, p2 -> 0.5, p3 -> 0.5
#lattice size -> 50

##DYNAMIC EQ
#p1 -> 0.5, p2 -> 0.5, p3 -> 0.5
#lattice size -> 50

#CYCLIC WAVES
#BIG
#p1 -> 0.8, p2 -> 0.1, p3 -> 0.01
#lattice size -> 100

#SMALL 
#p1 -> 0.7, p2 -> 0.175, p3 -> 0.025
#lattice size -> 50


#create grid of spins i-rows, j-columns
#0 = Susceptible, 1 = Infected, 2 = Recovered 3 = Immune
def SIRS_array(lattice_size, imm):
    #setting up Boolean array
    array = np.zeros((lattice_size, lattice_size), dtype=int)
    
    for i in range(lattice_size):
        for j in range(lattice_size):
            #set array val to 0, 1 or 2 randomly
            random_num = random.randint(0, 2)
            #using given immunity fraction, check if any to be made immune, set to 3
            if roll(imm):
                array[i, j] = 3
            else:
                array[i, j] = random_num

    return array

#def blob(lattice_size):
#    array = np.zeros((lattice_size, lattice_size), dtype=int)
#    for i in range(lattice_size):
#        for j in range(lattice_size):
#            if i==lattice_size/2:#i < 5:
#                if j == lattice_size/2:#j <5:
#                    array[i, j] = 1
#            else:
#                array[i, j] = 0
#    return array

def roll(probability):
    x =  random.random() < probability
    return x

def nearest_neighbours(array, lattice_size, i, j):
    """
    Find nearest neighbours based on position, array and lattice size, assumes square lattice
    """
    #find index positions of nearest neighbours (loops round at boundaries)
    left = (i, j-1)
    right = (i, (j+1)%lattice_size)
    top = (i-1, j)
    bottom = ((i+1)%lattice_size, j)
    
    #return integer values at these positions
    nn_array = [array[left[0], left[1]],
                array[right[0], right[1]],
                array[top[0], top[1]],
                array[bottom[0], bottom[1]]]
    
    #If infected return True, otherwise return False

    if 1 in nn_array:
        infection=True
    else:
        infection=False
        
    return infection
    
def update_array(array, lattice_size, p1, p2, p3):
    """
    Update array based on SIRS rules
    S -> I reliant on p1 if nn infected, else unchanged
    I -> R reliant on p2
    R -> S reliant on p3
    
    copy to new array
    """
    
    #pick a random coordinate
    i = np.random.randint(0, len(array))
    j = np.random.randint(0, len(array))
    
    #update state of array position
    #S
    if array[i, j] == 0:
        #check nn, if one is infected
        if nearest_neighbours(array, lattice_size, i, j):
            #convert based on probability p1 i_n_visual
            if roll(p1):
                array[i, j] = 1
    #I, advance to R with probability p2
    elif array[i, j] == 1:
        if roll(p2):
            array[i, j] = 2
    #R, return to S with probability p3
    elif array[i, j] == 2:
        if roll(p3):
            array[i, j] = 0
            
    return True

def iterate_SIRS(lattice_size, iterations, p1, p2, p3, vis, imm):
    #make initial array
    array = SIRS_array(lattice_size, imm)
    #array = blob(lattice_size)
    #set up lists and variables
    infection_tot = []
    #include redundancy count, N defines how long before quitting
    N_redun = 10
    redundancy = 0
    i_n = 0
    for i in range(iterations):
        #find new matrix
        for _ in range(lattice_size**2):
            #update array
            update_array(array, lattice_size, p1, p2, p3)
            
        #plot every nth
        if (i%1==0) and (vis==0):
            plt.clf()
            im = plt.imshow(array, animated=True, cmap='hot')
            plt.colorbar(im)
            plt.pause(0.0005)
            
        #allow 100 sweeps to equilibrate
        if (i%5==0) and (i>100):
            i_n_prev = i_n
            #calc total no of infected sites
            i_n = np.count_nonzero(array == 1)
            infection_tot.append(i_n)
            #if i_n doesn't change by more than 0.001 for N iterations, break loop
            if (math.fabs(i_n_prev - i_n) < 0.001):
                redundancy += 1
            else:
                redundancy = 0
        
        #print sweeps every 100
        if (i%100==0) and (vis!=2):
            i_n_visual = np.count_nonzero(array == 1)
            if (vis==0 or vis==1):
                print("Sweep {}/{}\nTotal Infection: {:.4f}".format(i, iterations, i_n_visual))
        
        #redundancy check
        if redundancy == N_redun:
            print("No changes after {} sweeps, quitting...".format(N_redun))
            return infection_tot
            break
        
    return infection_tot

def run_code(lattice_size, iterations, p1, p2, p3, vis, imm):
    #convert sys arguments to floats/ints 
    lattice = int(lattice_size)
    iterations = int(iterations)
    p1 = float(p1)
    p2 = float(p2)
    p3 = float(p3)
    vis = int(vis)
    imm = float(imm)
    
    #run iterator, returns total number of infections at each iteration
    inf_av = iterate_SIRS(lattice, iterations, p1, p2, p3, vis, imm)
    #determine average I values
    inf_avnp = np.array(inf_av)
    #calculate average fraction of infected sites
    inf = inf_avnp/2500 
    #plot avg I by time
    
    time_list = np.linspace(0, len(inf), num=len(inf), endpoint=False)
    time_list = time_list*5
    
    if (vis==1):
        plt.clf()
        plt.plot(time_list, inf)
        plt.ylabel("average infected fraction")
        plt.xlabel("time")
        #plt.scatter(time_list, inf)
        plt.show()
        with open("SIRSaverageInfectedFraction.txt", "w") as f:
            for i in range(len(inf)):
                inf_ = str(inf[i])
                inf_ = inf_.strip("[]")
                inf_ = inf_.replace(",", "")
                f.write(inf_ + "\n")

    return inf_av

if __name__ == "__main__":
    if len(sys.argv) == 8:
        run_code(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6], sys.argv[7])
    #if no immunity fraction
    elif len(sys.argv) == 7:
        run_code(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6], 0)
    else:
        print("\nScript takes at least 6 arguments, " + str(len(sys.argv)-1) + " were given")
        print("\nPlease input:\n\nLATTICE SIZE\n\nITERATIONS\n\nProbability of Infection\n\nProbability of Recovery\n\nProbability of Re-susceptibility\n\nVis\n 0 - Animation\n 1 - Plot of Infected Fraction against time\n\nImmunity Fraction")
    
    