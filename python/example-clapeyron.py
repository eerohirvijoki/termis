# import libraries and set units
import numpy as np
import matplotlib.pyplot as plt
import pyromat as pm
pm.config['unit_pressure']='Pa' # default is (bar)
pm.config['unit_energy']='J'    # default is (kJ)
pm.config['unit_molar']='mol'   # default is (kmol)

# load substance data
h2o=pm.get('mp.H2O')

# critical state and triple line information
T_crit,_=h2o.critical() # K
T_trp,_=h2o.triple() # K
v_liq_trp,v_vap_trp=h2o.vs(T=T_trp) # m^3/kg

# saturation curve and slope from pyromat
T=np.linspace(T_trp,T_crit,201) #K
psat=h2o.ps(T=T) # Pa
dpsat_dT=np.gradient(psat,T) # Pa/K

# saturation curve slope implied by the Clapeyron equation
# (avoid the singularity at the critical point by excluding it)
v_liq,v_vap=h2o.vs(T=T[:-1]) # m^3/kg
h_liq,h_vap=h2o.hs(T=T[:-1]) # J/kg
dpsat_dT_clap=(h_vap-h_liq)/(T[:-1]*(v_vap-v_liq)) # Pa/K

# compare the results visually by plotting the slopes
fig,ax=plt.subplots(figsize=(5,4))
ax.plot(T-273.15,dpsat_dT*1e-5,color='blue',
        linewidth=3,label=f'Pyromat')
ax.plot(T[:-1]-273.15,dpsat_dT_clap*1e-5,color='orange',
        linestyle='dashed',linewidth=2,label=f'Clapeyron')

# tune and save the figure
ax.legend()
ax.grid(which='major',color='#CCCCCC',linestyle='-',linewidth=1)
ax.grid(which='minor',color='#CCCCCC',linestyle=':',linewidth=0.5)
ax.set_xlabel(r'$T\,(^\circ\text{C})$')
ax.set_ylabel(r'$dp_\text{sat}/dT\,(\text{bar}\,\text{K}^{-1})$')
ax.set_yscale('log')
ax.set_xlim([0,400])
plt.savefig('../figs/example-fig-clapeyron.svg',bbox_inches='tight')
plt.close(fig)           



