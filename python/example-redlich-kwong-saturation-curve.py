# load libraries and classes
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import (AutoMinorLocator,MultipleLocator)
from matplotlib.lines import Line2D
from redlichkwong import RedlichKwong

# specify substance data
# that resembles carbon dioxide
T_c=30.98+273.15 # K
p_c=73.77e5 # Pa
M=44.01e-3 # kg/mol
R=8.3145 # J/mol/K
R_s=R/M # J/kg/K

# assume the isochoric specific heat to be
# a constant with a value of 1.0 kJ/kg/K
cv_coeffs=[0,0,1e3/R_s] #

# instantiate the Redlich-Kwong model
rk=RedlichKwong(R_s=R_s,T_c=T_c,p_c=p_c,cv_coeffs=cv_coeffs)

# plot the saturation curve in a $v$-$T$ diagram
fig,ax=plt.subplots(figsize=(6,5))
T_min=273.15-55 # K

# Redlich-Kwong prediction
T=np.linspace(T_min,T_c,101) # K
vs_liq=np.zeros(T.shape)
vs_vap=np.zeros(T.shape)
for i,T_i in enumerate(T[:-1]):
    _,vs_liq[i],vs_vap[i]=rk.psat_vliq_vvap(T_i)
vs_liq[-1]=rk.vc
vs_vap[-1]=rk.vc
ax.plot(T-273.15,vs_liq*1e3,color='red')
ax.plot(T-273.15,vs_vap*1e3,color='green')

# and compare with pyromat prediction
import pyromat as pm
pm.config['unit_pressure']='Pa' # default is (bar)
pm.config['unit_energy']='J'    # default is (kJ)
pm.config['unit_molar']='mol'   # default is (kmol)
co2=pm.get('mp.CO2')
T_c,p_c=co2.critical()
T=np.linspace(T_min,T_c,101) # K
vs_liq,vs_vap=co2.vs(T) # m^3/kg
ax.plot(T-273.15,vs_liq*1e3,color='red',linestyle='dashed')
ax.plot(T-273.15,vs_vap*1e3,color='green',linestyle='dashed')

# fine-tune the figure
empty = Line2D([], [], linestyle="none")
rk_liq = Line2D([0], [0],color="red",linewidth=2)
rk_vap = Line2D([0], [0],color="green",linewidth=2)
pm_liq = Line2D([0], [0],color="red",linewidth=2,linestyle='dashed')
pm_vap = Line2D([0], [0],color="green",linewidth=2,linestyle='dashed')
handles = [empty, rk_liq, rk_vap, empty, pm_liq, pm_vap]
labels = ["Redlich-Kwong:", "Saturated liquid", "Saturated vapor",
          "Pyromat:","Saturated liquid","Saturated vapor"]
ax.legend(handles=handles, labels=labels, loc="upper center",
          bbox_to_anchor=(0.5, 1.02), ncol=2, frameon=False)
ax.set_ylabel(r'$v\,(\ell/\text{kg})$')
ax.set_xlabel(r'$T\,(^\circ\text{C})$')
ax.grid(which='major',color='#CCCCCC',linestyle='-',linewidth=1)
ax.grid(which='minor',color='#CCCCCC',linestyle=':',linewidth=0.5)
ax.xaxis.set_major_locator(MultipleLocator(10))
ax.xaxis.set_minor_locator(AutoMinorLocator(5))
ax.set_yscale('log')
ax.set_xlim([T_min-273.15,40])

# save the figure
fig.savefig('../figs/example-fig-redlich-kwong-saturation-curve.svg',bbox_inches='tight')
plt.close(fig)


    

