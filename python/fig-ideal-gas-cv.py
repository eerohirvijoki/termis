import numpy as np
import pyromat as pm
import matplotlib.pyplot as plt
from matplotlib.ticker import (AutoMinorLocator,MultipleLocator)
from matplotlib.lines import Line2D

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.serif": ["Computer Modern Roman"],
    "text.latex.preamble": r"""
        \usepackage{amsmath} 
        \usepackage{amssymb}
    """
})


pm.config['unit_pressure']='Pa' 
pm.config['unit_energy']='J'    
pm.config['unit_molar']='mol'

names=[r'$\text{O}_2$',r'$\text{N}_2$',r'$\text{NO}_2$', r'$\text{CO}_2$']
subs=[  'ig.O2',        'ig.N2',        'ig.NO2',         'ig.CO2']
T_min=0 # C
T_max=2000 # C
T=np.linspace(T_min,T_max,1001)+273.15

fig,ax=plt.subplots(figsize=(6, 5))
for sub, name in zip(subs,names):
    data=pm.get(sub)
    cv=data.cv(T=T)
    ax.plot(T-273.15,cv*1e-3,label=name)

ax.set_xlim(T_min,T_max)
ax.grid(which='major',color='#CCCCCC',linestyle='-',linewidth=0.3)
ax.grid(which='minor',color='#E6E6E6',linestyle='-',linewidth=0.2)
ax.xaxis.set_minor_locator(AutoMinorLocator(5))
ax.xaxis.set_major_locator(MultipleLocator(500))

ax.yaxis.set_minor_locator(AutoMinorLocator(5))
ax.yaxis.set_major_locator(MultipleLocator(0.1))
ax.legend()
ax.set_xlabel(r'$T\,(^\circ\text{C})$')
ax.set_ylabel(r'$c_v\,(\text{kJ}/\text{kg}/\text{K})$')
fig.savefig('../figs/fig-ideal-gas-cv.svg',bbox_inches='tight')
plt.close(fig)
