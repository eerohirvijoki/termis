import numpy as np
import pyromat as pm
import matplotlib.pyplot as plt
from matplotlib.ticker import (AutoMinorLocator,MultipleLocator)
from matplotlib.lines import Line2D
from labellines import labelLines

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.serif": ["Computer Modern Roman"],
    "text.latex.preamble": r"""
        \usepackage{amsmath} 
        \usepackage{amssymb}
    """
})

# load substance data and reference points
h2o=pm.get('mp.H2O')
T_c,_=h2o.critical()
T_trp,_=h2o.triple()

# create a f-v diagram
fig,ax=plt.subplots(figsize=(6,5))

# limits
v_min = 1e-3 # m^3/kg
v_max = 3e-2 # m^3/kg
v=np.linspace(v_min,v_max,201) #
T=np.linspace(200,400,21)+273.15 # K
T_label_xvals=np.ones(v.shape)*2e-2

# temperature isocontours
for Ti in T:
    f=h2o.f(T=Ti,v=v) # kJ/kg
    ax.plot(v,f,label=f'{Ti-273.15:g}',color='black')
labelLines(ax.get_lines(),xvals=T_label_xvals,
           align=True,fontsize=8)

# saturation curve
Ts=np.linspace(T_trp,T_c,501)
vs_liq,vs_vap=h2o.vs(T=Ts)
fs_liq,fs_vap=h2o.fs(T=Ts)
ax.plot(vs_liq,fs_liq,color='red',linewidth=2)
ax.plot(vs_vap,fs_vap,color='green',linewidth=2)

# adjust grid
ax.grid(which='major',color='#CCCCCC',linestyle='-',linewidth=1)
ax.grid(which='minor',color='#CCCCCC',linestyle=':',linewidth=0.5)
ax.xaxis.set_major_locator(MultipleLocator(0.005))
ax.yaxis.set_major_locator(MultipleLocator(100))
ax.xaxis.set_minor_locator(AutoMinorLocator(5))
ax.yaxis.set_minor_locator(AutoMinorLocator(5))
ax.set_xlabel(r'$v\,(\text{m}^3/\text{kg})$')
ax.set_ylabel(r'$f\,(\text{kJ}/\text{kg})$')
ax.set_xlim([v_min,v_max])
ax.set_ylim([-1000,-400])
line_T = Line2D([0], [0],color='black',linewidth=1)
line_liq = Line2D([0], [0],color="red",linewidth=2)
line_vap = Line2D([0], [0],color="green",linewidth=2)
ax.legend(handles=[line_T,line_liq,line_vap],labels=[r'$T\,(^\circ\text{C})$','Saturated liquid','Saturated vapor'],loc='upper center',frameon=False,bbox_to_anchor=(0.5, 1.08),ncol=3)

# annotate
T=300+273.15
f_liq,f_vap=h2o.fs(T=T);f_liq=f_liq[0];f_vap=f_vap[0]
v_liq,v_vap=h2o.vs(T=T);v_liq=v_liq[0];v_vap=v_vap[0]
ax.plot([v_vap,v_vap],[f_liq,f_vap],color='blue',linestyle='dashed')
ax.annotate(r'$\Delta f=$'+f'{f_vap-f_liq:.1f}'+r'$\,(\text{kJ}/\text{kg})$', xy=(v_vap, (f_liq+f_vap)/2),
            xytext=(10, 0), textcoords='offset points',
            ha='center', va='center', color='blue',rotation=90)
ax.plot([v_liq,v_vap],[f_liq,f_liq],color='blue',linestyle='dashed')
ax.annotate(r'$\Delta v=$'+f'{(v_vap-v_liq)*1e3:.2f}'+r'$\,(\ell/\text{kg})$', xy=((v_liq+v_vap)/2, f_liq),
            xytext=(0, 10), textcoords='offset points',
            ha='center', va='center', color='blue')

# save the figure
plt.savefig('../figs/example-fig-fv-T-H2O.svg',bbox_inches='tight')
plt.close(fig)
