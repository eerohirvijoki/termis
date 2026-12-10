# specifcy two state points
T_0=273.15+30 # K
v_0=0.002 # m^3/kg

T_1=273.15+40 # K
v_1=0.003 # m^3/kg

print('State points:')
print(f'(T_0, v_0) = ({T_0-273.15:g} C, {v_0:g} m^3/kg)')
print(f'(T_1, v_1) = ({T_1-273.15:g} C, {v_1:g} m^3/kg)')

# evaluate and print the state function values
# and differences with pyromat
import pyromat as pm
pm.config['unit_pressure']='Pa' 
pm.config['unit_energy']='J'    
pm.config['unit_molar']='mol'

co2=pm.get('mp.CO2')
u_0=co2.e(T=T_0,v=v_0)[0]*1e-3 # kJ/kg
h_0=co2.h(T=T_0,v=v_0)[0]*1e-3 # kJ/kg
s_0=co2.s(T=T_0,v=v_0)[0]*1e-3 # kJ/kg
u_1=co2.e(T=T_1,v=v_1)[0]*1e-3 # kJ/kg
h_1=co2.h(T=T_1,v=v_1)[0]*1e-3 # kJ/kg
s_1=co2.s(T=T_1,v=v_1)[0]*1e-3 # kJ/kg/K

print('Pyromat values')
print(f'(u_0, u_1, u_1-u_0) = ({u_0:g}, {u_1:g}, {u_1-u_0:g}) (kJ/kg)')
print(f'(h_0, h_1, h_1-h_0) = ({h_0:g}, {h_1:g}, {h_1-h_0:g}) (kJ/kg)')
print(f'(s_0, s_1, s_1-s_0) = ({s_0:g}, {s_1:g}, {s_1-s_0:g}) (kJ/kg/K)')

# evaluate and print the state function values
# and differences with coolprop
import CoolProp as CP
from CoolProp import AbstractState

co2=AbstractState('HEOS','CarbonDioxide')
co2.update(CP.DmassT_INPUTS,1/v_0,T_0)
u_0=co2.umass()*1e-3 # kJ/kg
h_0=co2.hmass()*1e-3 # J/kg
s_0=co2.smass()*1e-3 # J/kg/K
co2.update(CP.DmassT_INPUTS,1/v_1,T_1)
u_1=co2.umass()*1e-3 # kJ/kg
h_1=co2.hmass()*1e-3 # kJ/kg
s_1=co2.smass()*1e-3 # kJ/kg/K

print('CoolProp values')
print(f'(u_0, u_1, u_1-u_0) = ({u_0:g}, {u_1:g}, {u_1-u_0:g}) (kJ/kg)')
print(f'(h_0, h_1, h_1-h_0) = ({h_0:g}, {h_1:g}, {h_1-h_0:g}) (kJ/kg)')
print(f'(s_0, s_1, s_1-s_0) = ({s_0:g}, {s_1:g}, {s_1-s_0:g}) (kJ/kg/K)')
