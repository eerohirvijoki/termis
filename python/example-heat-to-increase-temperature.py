# import data library and set SI units
import pyromat as pm
pm.config['unit_pressure']='Pa' 
pm.config['unit_energy']='J'    
pm.config['unit_molar']='mol'

# instantiate the substance model
h2o=pm.get('mp.H2O')

# set the pressure and the starting and ending
# temperatures for the heating process
p=1e5 # Pa (1 bar)
T_0=273.15+0.02 # K (slightly above the triple point of 0.01 C)
T_1=273.15+99.6 # K (slightly below the boiling point of 99.61 C)

# create a vector of temperature values
# calculate the corresponding c_p values
import numpy as np
T=np.linspace(T_0,T_1,101) # K
cp=h2o.cp(T=T,p=p) # J/kg/K

# calculate the integral with trapezoidal rule
q=0.5*(cp[1:]+cp[:-1]).dot(T[1:]-T[:-1]) # J/kg

# print the result
print(f'q = {q*1e-3:g} (kJ/kg)')


