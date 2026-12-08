# Import library and set SI units
import pyromat as pm
pm.config['unit_pressure']='Pa' 
pm.config['unit_energy']='J'    
pm.config['unit_molar']='mol'

# instantiate the model
h2o=pm.get('mp.H2O')

# specify the state point
T=500+273.15 # K
v=1e-2 # m^3/kg

# calculate u, h, and s
u=h2o.e(T=T,v=v)[0] # J/kg
h=h2o.h(T=T,v=v)[0] # J/kg
s=h2o.s(T=T,v=v)[0] # J/kg/K

# print the values
print(f'u = {u*1e-3:g} (kJ/kg)')
print(f'h = {h*1e-3:g} (kJ/kg)')
print(f's = {s*1e-3:g} (kJ/kg/K)')

# Import libraries
import CoolProp as CP
from CoolProp import AbstractState

# Instantiate water as the substance
h2o=AbstractState('HEOS','Water')

# specify the state point
T=500+273.15 # K
v=1e-2 # m^3/kg

# calculate the u, h, and s for the state 0
h2o.update(CP.DmassT_INPUTS, 1/v, T)
u = h2o.umass() # J/kg
h = h2o.hmass() # J/kg
s = h2o.smass() # J/kg/K

# print the values
print(f'u = {u*1e-3:g} (kJ/kg)')
print(f'h = {h*1e-3:g} (kJ/kg)')
print(f's = {s*1e-3:g} (kJ/kg/K)')
