import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import (AutoMinorLocator,MultipleLocator)
from labellines import labelLines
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


# make figure
fig,ax=plt.subplots(figsize=(6,5))

# Argon gas
m_i=6.63e-26 # kg
k_B=1.380649e-23 # J/K

# temperature values 
T=np.array([-50,20,200,800])+273.15 # K
v_min=0 # m/s
v_max=2000 # m/s
v=np.linspace(v_min,v_max,201)
for i,Ti in enumerate(T):
    x=np.sqrt(m_i/(k_B*Ti))*v
    P=(m_i/(2*np.pi*k_B*Ti))**(1/2)*4*np.pi*x**2*np.exp(-x**2/2)
    ax.plot(v,P,label=r'$T=$'+f' {Ti-273.15:g}'+r'$^\circ\text{C}$',linewidth=2)

# set axes
ax.grid(which='major',color='#CCCCCC',linestyle='-',linewidth=0.3)
ax.grid(which='minor',color='#E6E6E6',linestyle='-',linewidth=0.3)
ax.xaxis.set_minor_locator(AutoMinorLocator(5))
ax.yaxis.set_minor_locator(AutoMinorLocator(5))
ax.yaxis.set_major_locator(MultipleLocator(0.005))
ax.xaxis.set_major_locator(MultipleLocator(500))
ax.set_xlabel(r'$v\,(\text{m}/\text{s})$')
ax.set_ylabel(r'$P(v)\,(\text{s}/\text{m})$')
ax.legend()
ax.set_ylim([0,0.02])
ax.set_xlim([v_min,v_max])
fig.savefig('../figs/fig-maxwell-boltzmann-speed-distribution.svg',bbox_inches='tight')
plt.close(fig)
