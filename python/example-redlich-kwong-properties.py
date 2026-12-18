# load libraries
import numpy as np
from redlichkwong import RedlichKwong
import pyromat as pm
pm.config['unit_pressure']='Pa' # default is (bar)
pm.config['unit_energy']='J'    # default is (kJ)
pm.config['unit_molar']='mol'   # default is (kmol)

# substance properties
R=8.31446261815324 # J/mol/K
M=44.0095e-3 # kg/mol
R_s=R/M # J/kg/mol
T_c=30.98+273.15 # K
p_c=73.77e5 # Pa

# NASA-9 coefficients for the ideal gas specific
# heat valid in the range [200,1000] K
cv_coeffs=[4.943650540E+04, # a_{-2}
           -6.264116010E+02, # a_{-1}
           5.301725240E+00-1, # a_0
           2.503813816E-03, # a_1
           -2.127308728E-07, # a_2
           -7.689988780E-10, # a_3
           2.849677801E-13] # a_4

# instantiate the redlich-kwong substance
rk=RedlichKwong(R_s=R_s,T_c=T_c,p_c=p_c,cv_coeffs=cv_coeffs)

# instantiate the pyromat model for CO2
co2=pm.get('mp.CO2')
T_c,p_c,d_c=co2.critical(density=True)

# choose two points, one from within
# and the second outside the two-phase region
T_0=T_c-15 # K
v_0=1/d_c*2 # m^3/kg

T_1=T_c+5 # K
v_1=1/d_c*10 # m^3/kg

# evaluate the specific entropy and enthalpy
# the state points
s0_rk=rk.s_from_vT(v_0,T_0) # J/kg/K
s1_rk=rk.s_from_vT(v_1,T_1) # J/kg/K
h0_rk=rk.h_from_vT(v_0,T_0) # J/kg
h1_rk=rk.h_from_vT(v_1,T_1) # J/kg

s0_pm=co2.s(T=T_0,v=v_0)[0] # J/kg/K
s1_pm=co2.s(T=T_1,v=v_1)[0] # J/kg/K
h0_pm=co2.h(T=T_0,v=v_0)[0] # J/kg
h1_pm=co2.h(T=T_1,v=v_1)[0] # J/kg

# print the results
print(f'Redlich-Kwong:')
print(f's_0 = {s0_rk*1e-3:g} (kJ/kg/K)')
print(f's_1 = {s1_rk*1e-3:g} (kJ/kg/K)')
print(f'ds  = {(s1_rk-s0_rk)*1e-3:g} (kJ/kg/K)')
print(f'h_0 = {h0_rk*1e-3:g} (kJ/kg/K)')
print(f'h_1 = {h1_rk*1e-3:g} (kJ/kg/K)')
print(f'dh  = {(h1_rk-h0_rk)*1e-3:g} (kJ/kg/K)')
print(f'--------')
print(f'Pyromat:')
print(f's_0 = {s0_pm*1e-3:g} (kJ/kg/K)')
print(f's_1 = {s0_pm*1e-3:g} (kJ/kg/K)')
print(f'ds  = {(s1_pm-s0_pm)*1e-3:g} (kJ/kg/K)')
print(f'h_0 = {h0_pm*1e-3:g} (kJ/kg/K)')
print(f'h_1 = {h1_pm*1e-3:g} (kJ/kg/K)')
print(f'dh  = {(h1_pm-h0_pm)*1e-3:g} (kJ/kg/K)')
    
