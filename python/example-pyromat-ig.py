# specify temperature and pressure at two state points
T_0=1200+273.15 # K
p_0=10e5 # Pa
T_1=600+273.15 # K
p_1=2e5 # Pa

# import pyromat library and set SI units
import pyromat as pm
pm.config['unit_pressure']='Pa' 
pm.config['unit_energy']='J'    
pm.config['unit_molar']='mol'

# Calculate internal energy, enthalpy, and entropy
# at the state points for oxygen assuming it to
# behave as an ideal gas
o2=pm.get('ig.O2')
u_0=o2.e(T=T_0,p=p_0)[0]*1e-3 # kJ/kg
u_1=o2.e(T=T_1,p=p_1)[0]*1e-3 # kJ/kg
h_0=o2.h(T=T_0,p=p_0)[0]*1e-3 # kJ/kg
h_1=o2.h(T=T_1,p=p_1)[0]*1e-3 # kJ/kg
s_0=o2.s(T=T_0,p=p_0)[0]*1e-3 # kJ/kg/K
s_1=o2.s(T=T_1,p=p_1)[0]*1e-3 # kJ/kg/K

# print results
print(f'u_1-u_0 = {u_1-u_0:g} (kJ/kg)')
print(f'h_1-h_0 = {h_1-h_0:g} (kJ/kg)')
print(f's_1-s_0 = {s_1-s_0:g} (kJ/kg/K)')
