# Import libraries
import CoolProp as CP
from CoolProp import AbstractState
from scipy.integrate import quad

# Instantiate water as the substance
h2o=AbstractState('HEOS','Water')

# Initial and final states
T_0=500+273.15; v_0=1e-2;
T_1=200+273.15; v_1=1e-0;

# Define two curves with respect to l in [0,1]
# from the initial state to the final state
def curve_a(l):
    T=T_0+(T_1-T_0)*(1-np.cos(l*np.pi/2))
    v=v_0+(v_1-v_0)*np.sin(l*np.pi/2)
    T_dot=np.pi/2*np.sin(l*np.pi/2)*(T_1-T_0)
    v_dot=np.pi/2*np.cos(l*np.pi/2)*(v_1-v_0)
    return T,v,T_dot,v_dot

def curve_b(l):
    T=T_0-(T_1-T_0)*np.cos(np.pi+(1-l)*np.pi/2)
    v=v_0+(v_1-v_0)*(1+np.sin(np.pi+(1-l)*np.pi/2))
    T_dot=(T_1-T_0)*(-np.pi/2)*np.sin(np.pi+(1-l)*np.pi/2)
    v_dot=(v_1-v_0)*(-np.pi/2)*np.cos(np.pi+(1-l)*np.pi/2)
    return T,v,T_dot,v_dot

# The integrand function with for the
# parametrized line integral
def du_dl_func(l,curve):
    T,v,dT_dl,dv_dl=curve(l)
    h2o.update(CP.DmassT_INPUTS,1/v,T)
    p=h2o.p() # Pa
    cv=h2o.cvmass() # J/kg
    cp=h2o.cpmass() # J/kg
    beta_p=h2o.isobaric_expansion_coefficient() # 1/K
    kappa_T=h2o.isothermal_compressibility() # 1/Pa
    return cv*dT_dl+(T*beta_p/kappa_T-p)*dv_dl # J/kg

# Calculate the parametrized line integral for the change
# in the specific internal energy
delta_u_a,_=quad(du_dl_func,0,1,args=(curve_a,))
delta_u_b,_=quad(du_dl_func,0,1,args=(curve_b,))

# Print the results
print(f'Curve a: Delta u = {delta_u_a*1e-3:g} (kJ/kg)')
print(f'Curve b: Delta u = {delta_u_b*1e-3:g} (kJ/kg)')


# visualize the two curves between the state variable
# points in a v-T diagram
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import (AutoMinorLocator,MultipleLocator)
plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.serif": ["Computer Modern Roman"],
    "text.latex.preamble": r"""
        \usepackage{amsmath} 
        \usepackage{amssymb}
    """
})

fig,ax=plt.subplots(figsize=(6,5))

# critical point and triple line informatio
# for plotting the saturation curves
T_crit=h2o.T_critical() # K
p_crit=h2o.p_critical() # Pa
rho_crit=h2o.rhomass_critical() # kg/m^3
T_trp=h2o.Ttriple() # K
p_trp=h2o.trivial_keyed_output(CP.iP_triple) # Pa

# saturation curve data
Ts=np.linspace(T_trp,T_crit,501) 
vs_vap=np.zeros(Ts.shape) 
vs_liq=np.zeros(Ts.shape) 
for i,T in enumerate(Ts):
    h2o.update(CP.QT_INPUTS, 0, T)
    vs_liq[i]=1/h2o.rhomass() # m^3/kg
    h2o.update(CP.QT_INPUTS, 1, T)
    vs_vap[i]=1/h2o.rhomass() # m^3/kg

# evaluate the two curves
l=np.linspace(0,1,201)
T1,v1,_,_=curve_a(l)
T2,v2,_,_=curve_b(l)

# plot the saturation curves and the two specific curves
ax.plot(T_0-273.15,v_0,marker='o',markersize=5,color='black')
ax.plot(T_1-273.15,v_1,marker='o',markersize=5,color='black')
ax.plot(Ts-273.15, vs_liq, 'r-')
ax.plot(Ts-273.15, vs_vap, 'g-')
ax.plot(T1-273.15, v1, color='black',linestyle='dashed')
ax.plot(T1-273.15, v2, color='black',linestyle='dotted')
ax.set_yscale('log')
ax.set_xlim(0, 600)
ax.set_ylim(1e-3,1e1)
ax.grid(which='major',color='#CCCCCC',linestyle='-',linewidth=0.3)
ax.grid(which='minor',color='#CCCCCC',linestyle='-',linewidth=0.3)
ax.xaxis.set_minor_locator(AutoMinorLocator(5))
ax.set_xlabel(r'$T\,(^\circ\text{C})$')
ax.set_ylabel(r'$v\,(\text{m}^3/\text{kg})$')
line_1 = Line2D([0], [0],color="black",linewidth=2,linestyle='dashed')
line_2 = Line2D([0], [0],color="black",linewidth=2,linestyle='dotted')
line_liq = Line2D([0], [0],color="red",linewidth=2)
line_vap = Line2D([0], [0],color="green",linewidth=2)
ax.legend(handles=[line_1,line_2,line_liq,line_vap],
          labels=['Curve a', 'Curve b','Saturated liquid',
                  'Saturated vapor'],
          loc='upper center',frameon=False,
          bbox_to_anchor=(0.65, 1.0),ncol=2)
fig.savefig('../figs/example-fig-delta-u-curves.svg',
            bbox_inches='tight')
plt.close(fig)





