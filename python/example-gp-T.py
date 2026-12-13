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
T_c,p_c=h2o.critical()
T_trp,p_trp=h2o.triple()

# create a g-p diagram
fig,ax=plt.subplots(figsize=(6,5))

# limits
p_min = 75 # bar
p_max = 300 # bar
p=np.linspace(p_min,p_max,201) #
T=np.linspace(200,400,21)+273.15 # K
T_label_xvals=np.ones(p.shape)*230

# temperature isocontours
for Ti in T:
    g=h2o.g(T=Ti,p=p) # kJ/kg
    ax.plot(p,g,label=f'{Ti-273.15:g}',color='black')
labelLines(ax.get_lines(),xvals=T_label_xvals,
           align=True,fontsize=8)

# saturation curve
Ts=np.linspace(T_trp,T_c,501)
ps=h2o.ps(T=Ts) 
gs=h2o.gs(T=Ts) 
ax.plot(ps,gs,color='red',linewidth=2)
ax.plot(ps,gs,color='green',linewidth=2,linestyle=(0,(8,8)))

# adjust grid
ax.grid(which='major',color='#CCCCCC',linestyle='-',linewidth=1)
ax.grid(which='minor',color='#CCCCCC',linestyle=':',linewidth=0.5)
ax.xaxis.set_major_locator(MultipleLocator(25))
ax.yaxis.set_major_locator(MultipleLocator(50))
ax.xaxis.set_minor_locator(AutoMinorLocator(5))
ax.yaxis.set_minor_locator(AutoMinorLocator(5))
ax.set_xlabel(r'$p\,(\text{bar})$')
ax.set_ylabel(r'$g\,(\text{kJ}/\text{kg})$')
ax.set_xlim([p_min,p_max])
ax.set_ylim([-850,-550])
line_T = Line2D([0], [0],color='black',linewidth=1)
line_liq = Line2D([0], [0],color="red",linewidth=2)
line_vap = Line2D([0], [0],color="green",linewidth=2)
ax.legend(handles=[line_T,line_liq,line_vap],labels=[r'$T\,(^\circ\text{C})$','Saturated liquid','Saturated vapor'],loc='upper center',frameon=False,bbox_to_anchor=(0.5, 1.08),ncol=3)


# annotate
T=350+273.15
g=h2o.gs(T=T)[0]
p=h2o.ps(T=T)[0]
vs_liq,vs_vap=h2o.vs(T=T);vs_liq=vs_liq[0];vs_vap=vs_vap[0] # m^3/kg
dg_dp_vap=vs_vap*1e2 # kJ/kg/bar
dg_dp_liq=vs_liq*1e2 # kJ/kg/bar
dp=75 # bar
ax.plot([p-dp,p],[g-dg_dp_vap*dp,g],color='blue',linestyle='dashed')
ax.plot([p-dp,p],[g,g],color='blue',linestyle='dashed')
ax.annotate(r'$\Delta p=$'+f'{dp:.1f}'+r'$\,(\text{bar})$',
            xy=(p-dp/2, g),
            xytext=(0, 10), textcoords='offset points',
            ha='center', va='center', color='blue',rotation=0)
ax.plot([p-dp,p-dp],[g-dg_dp_vap*dp,g],color='blue',linestyle='dashed')
ax.annotate(r'$\Delta g=$'+f'{dg_dp_vap*dp:.1f}'+r'$\,(\text{kJ}/\text{kg})$',
            xy=(p-dp, g-dg_dp_vap*dp/2),
            xytext=(-10, 0), textcoords='offset points',
            ha='center', va='center', color='blue',rotation=90)

dp=125
ax.plot([p,p+dp],[g,g+dg_dp_liq*dp],color='blue',linestyle='dashed')
ax.plot([p,p+dp],[g,g],color='blue',linestyle='dashed')
ax.annotate(r'$\Delta p=$'+f'{dp:.1f}'+r'$\,(\text{bar})$',
            xy=(p+dp/2, g),
            xytext=(0, -10), textcoords='offset points',
            ha='center', va='center', color='blue',rotation=0)
ax.plot([p+dp,p+dp],[g,g+dg_dp_liq*dp],color='blue',linestyle='dashed')
ax.annotate(r'$\Delta g=$'+f'{dg_dp_liq*dp:.1f}'+r'$\,(\text{kJ}/\text{kg})$',
            xy=(p+dp, g+dg_dp_liq*dp/2),
            xytext=(10, 0), textcoords='offset points',
            ha='center', va='center', color='blue',rotation=90)

# save the figure
plt.savefig('../figs/example-fig-gp-T-H2O.svg',bbox_inches='tight')
plt.close(fig)
