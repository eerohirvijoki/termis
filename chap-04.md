---
numbering:
  enumerator: "4.%s"
  heading_1: true
  heading_2: true
  heading_3: true
---

# 4 Thermodynamic closure
This chapter establishes the thermodynamic framework that culminates in the Helmholtz and Gibbs specific free energy functions $f$ and $g$ for pure substances. Once these functions are known in terms of their natural variables, the other thermodynamic properties can be obtained through differentiation. This provides the theoretical foundation for thermodynamic property libraries such as pyromat and coolprop. More fundamentally, the differential relations connecting  the specific internal energy $u$, enthalpy $h$, and entropy $s$ to the fluid's state variables temperature $T$, density $\rho$ or specific volume $v$, and pressure $p$ provide the thermodynamic closure required by the fluid equations. The resulting theory is later put to work in deriving convenient engineering relations, and the positioning of this chapter within the overall roadmap is illustrated in {numref}`fig-roadmap-chap-04`.

:::{figure} ./figs/fig-roadmap-chap-04.svg
:label: fig-roadmap-chap-04
:align: center
:width: 100%
The positioning of the chapter content with respect to the roadmap.
:::

Establishing this framework involves considering a restricted class of quasistatic fluid flows for which viscous contributions to the energy balance can be neglected. Under these conditions, the fluid's energy balance takes the form of the first law of thermodynamics. It provides the basis for introducing the specific internal energy as a state function of the thermodynamic variables and relating its derivatives to experimental data obtained during heating of the substance. A related state function, the specific enthalpy, also emerges and plays a fundamental role in energy engineering applications involving steady-flow devices.

An observation that, in every neighbourhood of an equilibrium state, there exist states that cannot be reached from it through a quasistatic process without addition or removal of heat, together with Carathéodory's theorem from mathematics, establishes the existence of entropy as a state function. This provides the foundation for the second law of thermodynamics. Although the mathematical argument establishing the existence of entropy is treated as an advanced topic, entropy and the second law are core results of thermodynamics. Once entropy has been introduced, the differential relations between the thermodynamic state functions and their natural variables lead to the specific Helmholtz and Gibbs free energies.

The chapter also develops supplementary theoretical foundations underlying these results. The fluid energy balance is first rearranged to classify mechanical contributions volumetric work pressure perturbations, and viscous dissipation, providing a basis for defining quasistatic processes. The path dependence of heat and volumetric work, together with the path independence of the change in internal energy in quasistatic processes, then provide the mathematical justification for internal energy to be a state function. These arguments are discussed in detail in the intermediate and advanced sections, while their results are summarized in the core sections. Readers primarily interested in the core engineering path may therefore skip the intermediate and advanced sections and focus on using the resulting thermodynamic relations to compute properties for a given state.

## Learning goals

The learning goals for this chapter are listed below. The goals to support the core path include the following.

- <span class="elementary"></span> This a learning goal on the core path.

The goals to support the intermediate and advanced paths are:

- <span class="intermediate"></span> This is an intermediate learning goal.

- <span class="advanced"></span> This is an advanced learning goal.


(sec-fundamental-relations)=
## <span class="elementary"></span> Thermodynamic state functions and relations

The modern underpinning of thermodynamics is statistical mechanics. In classical mechanics, the state of a system is determined by tracking the individual motion of all its particles. To describe properties of macroscopic systems such as fluids, this approach becomes impractical due to the sheer number of particles involved. As a resolution, statistical mechanics describes matter in thermal equilibrium in terms of macroscopic variables such as volume and temperature, while accounting for the underlying particle interactions through a statistical description.

The theory is built around three ensembles, each corresponding to a particular set of physical constraints. A microcanonical ensemble describes a system with a fixed number of particles, volume, and energy, essentially an isolated system. The ensemble comprises all possible system states consistent with these constraints, with each state assumed equally likely. A canonical ensemble describes a system with a fixed number of particles and volume in thermal contact with its surroundings at a specified temperature. Its possible system states can have different energies, and each state is assigned a probability that depends on its energy and the specified temperature. The third, the grand canonical ensemble, also allows the number of particles to vary, describing a system that can exchange both energy and particles with its surroundings.

The striking result of statistical mechanics is that each ensemble provides a function that encodes the underlying physics of the individual particles in terms of the macroscopic variables defining the ensemble. These functions, and their differentials, provide relations between the macroscopic thermodynamic properties of the system.

For a fixed amount of a pure, simple compressible substance in thermodynamic equilibrium, the canonical ensemble leads to the differential relation
:::{math}
du=Tds-pdv,
:::
referred to as the fundamental relation of thermodynamics. It relates the specific internal energy, temperature, pressure, and specific volume to a quantity $s$ called specific entropy. At first it might seem that by adopting the statistical mechanics result, one has only made the situation worse for finding an expression for internal energy. After all, the fundamental relation contains a completely new and undetermined state function. The contrary is true, though. The form of the fundamental relation ties the internal energy and entropy together in a specific way which actually reveals an expression for the derivative $(\partial u/\partial v)_T$ in terms of the equation of state.

To see this, subtract the total differential $d(Ts)=Tds+sdT$ from both sides of the fundamental relation and combine it with the total differential of specific internal energy on the left. Then
:::{math}
df=d(u-Ts)=-sdT-pdv.
:::
Since the left side remains a total differential, $f=u-Ts$ is a function. And since the right side contains the differentials $dT$ and $dv$, the natural coordinates of the function $f$ are $T$ and $v$, meaning
:::{math}
df=\left(\frac{\partial f}{\partial T}\right)_vdT+\left(\frac{\partial f}{\partial v}\right)_Tdv
:::
the right side then implies that the specific entropy and pressure are derivatives of the function $f$ according to
:::{math}
s=-\left(\frac{\partial f}{\partial T}\right)_v,\qquad
p=-\left(\frac{\partial f}{\partial v}\right)_T
:::
Futrher, since second derivatives of differentiable functions are exchangable, the existence of the function $f$ provides the derivative of entropy with respect to specific volume at constant temperature
:::{math}
\left(\frac{\partial s}{\partial v}\right)_T=-\frac{\partial}{\partial v}\frac{\partial f}{\partial T}=-\frac{\partial}{\partial T}\frac{\partial f}{\partial v}=\left(\frac{\partial p}{\partial T}\right)_v=\frac{\beta_p}{\kappa_T}
:::
If one then considers again the fundamental relation, one finds an expression for the derivative of internal energy with respect to specific volume at constant temperature
:::{math}
\begin{aligned}
&du=Tds-pdv \\
&\implies \left(\frac{\partial u}{\partial T}\right)_vdT+\left(\frac{\partial u}{\partial v}\right)_Tdv=T\left(\frac{\partial s}{\partial T}\right)_vdT+\left[T\left(\frac{\partial s}{\partial v}\right)_T-p\right]dv\\
&\implies \left(\frac{\partial u}{\partial v}\right)_T=T\left(\frac{\partial p}{\partial T}\right)_v-p
\end{aligned}
:::



(sec-energy-balance-between-equilibrium-states)=
## <span class="elementary"></span> Energy balance between two equilibrium states and the first law
As the first step in the process of uncovering the thermodynamic framework, one investigates the time integral of the total energy balance {numref}`eq-total-energy-balance-material-volume` over a material volume from one spatially homogenous stationary equilibrium state to another. Between the initial and final states, heating or cooling of the volume is allowed. The fluid may also move in complicated patterns inside the volume, but the movement of the volume boundary is controlled by a specifically tailored external force. A relation is then discovered that associates the change in fluid's specific internal energy to the heat applied per unit mass and the changes in the state variables. In this analysis, gravitational acceleration is omitted to allow formation of spatially homogenous equilibrium states. If necessary, experiments could be conducted in space to suppress gravitational effects on equilibrium states. 

For flow processes within a material volume $V(t)$ from one homogenous stationary equilibrium state at time $t_0$ to another at time $t_1$, denote with $U(t)$ and $KE(t)$ the instantaneous total internal and kinetic energies
:::{math}
U(t)=\int_{V(t)}\rho u dV, \qquad KE(t)=\int_{V(t)}\frac{1}{2}\rho|\bm{v}|^2dV.
:::
Denote with $\dot{Q}(t)$ and $Q$ the instantaneous heat rate and the total heat applied to the volume over the interval $t\in[t_0,t_1]$
:::{math}
\dot{Q}(t)=\int_{\partial V(t)}(-\bm{q})\cdot\bm{\hat{n}}dA+\int_{V(t)}q_VdV, \qquad Q=\int_{t_0}^{t_1}\dot{Q}dt,
:::
and with $\dot{W}(t)$ and $W$ the instantaneous mechanical contact work rate and the total contact work performed by the fluid over the same time interval
:::{math}
\dot{W}(t)=-\int_{\partial V(t)}\bm{v}\cdot\delta\bm{F}_s=-\int_{\partial V(t)}\bm{v}\cdot\bm{t}dA, \qquad W=\int_{t_0}^{t_1}\dot{W}dt.
:::
While the differential surface force $\delta\bm{F}_s$ is exerted onto the fluid, the minus sign in the work rate $\dot{W}$ accounts for the work the fluid does against the exerted force. In the absence of gravity, the total energy balance {numref}`eq-total-energy-balance-material-volume`, when integrated over the time interval $t\in[t_0,t_1]$, then provides
:::{math}
:label: eq-first-law-macroscopic
\Delta U=Q-W,
:::
where $\Delta U=U(t_1)-U(t_0)$ is the change in the total internal energy of the material volume. The change in the total kinetic energy $\Delta KE=KE(t_1)-KE(t_0)=0$ vanishes for the fluid is assumed to be at rest both in the initial and final equilibrium states. In literature, the equation {numref}`eq-first-law-macroscopic` is often referred to as the first law of thermodynamics in closed systems with varying interpretations. Here the equation is strictly used to describe energy conservation in the absence of gravitational effects between two homogenous equilibrium states that are at rest.

Consider then two experiments illustrated in {numref}`fig-heating-cylinder`. A fluid is confined in a cylinder with a movable piston. Initially, at time $t_0$, the fluid is at rest and in a thermodynamic equilibrium state with spatially homogenous temperature and pressure. The external force needed to maintain the piston in place corresponds to the equilibrium pressure of the fluid. Heating (or cooling) is then applied at the fluid boundary which causes temperature gradients to develop in the fluid. Through local thermal expansion (or shrinking), density gradients form, the fluid begins to move a little, and small pressure gradients develop. Depending on whether the external force is adjusted over time or not, the piston may stay in place as in {numref}`fig-heating-cylinder-constant-v` or move as in {numref}`fig-heating-cylinder-constant-p`. Once heat is turned off the fluid begins to settle as viscous effects and heat conductivity locally turn velocity and temperature gradients into internal energy, until a new spatially homogenous equilibrium state is reached at some later time $t_1$.
::::{figure}
:label: fig-heating-cylinder
:align: center
:width: 100%

(fig-heating-cylinder-constant-v)=
:::{image} ./figs/fig-heating-cylinder-constant-v.svg
:alt: Cylinder volume kept constant. The external force to keep the piston in place varies over time.
:width: 90%
:::

(fig-heating-cylinder-constant-p)=
:::{image} ./figs/fig-heating-cylinder-constant-p.svg
:alt: Cylinder volume is allowed to change. The external force to the piston remains constant.
:width: 90%
:::

Heating a substance in a cylinder. The initial and final states of the substance at times $t_0$ and $t_1$ are stationary and homogenous equilibrium states. Between the initial and final states, the substance is not necessarily in thermodynamical or mechanical equilibrium but can move and have spatially variying properties.
::::


On solid surfaces, the fluid velocity $\bm{v}|_{\partial V(t)}$ matches the surface velocity. If the external force $F(t)$ exerted onto the piston is carefully adjusted to exactly match the surface force the fluid exerts to the piston as in {numref}`fig-heating-cylinder-constant-v`, no net force is applied to the piston and it will not move. In such case the surface velocity of the fluid is zero at all times and the fluid performs no work. The energy balance between the initial and final equilibrium states then reduces to
:::{math}
:label: eq-delta-U-constant-V
(\Delta U)_{v_0}=(Q)_{v_0},
:::
where the notation $(\cdot)_{v}$ refers to a flow process where the average specific volume over the material volume remains constant (both mass and total volume remain fixed). The result implies that all of the heat applied is converted into fluid's internal energy in a constant volume. If the external force does not match the surface force, the piston experience a non-zero net force and begins to move. Consequently, the part of the fluid's surface touching the piston moves as well. On the piston surface, the fluid velocity is therefore $\bm{v}|_{A_p}=v_p\bm{\hat{z}}$ where $v_p(t)$ denotes the velocity of the piston with respect to the cylinder axis of orientation. Neither the work rate $\dot{W}(t)$ nor the total work $W$ the fluid does remain zero then. 

To relate the work the fluid does to the external force, one uses Newton's second law, according to which the piston velocity $v_p$ satisfies the differential equation
:::{math}
m_p\underbrace{\frac{dv_p}{dt}}_{\substack{\text{Piston}\\\text{accele-}\\\text{ration}}}=\overbrace{-\bm{\hat{z}}\cdot\underbrace{\int_{A_p(t)}\bm{t}dA}_{\substack{\text{Contact force}\\\text{exerted by}\\\text{the piston}\\\text{to the fluid}}}}^{\substack{\text{Component of the}\\\text{contact force exerted}\\\text{by the fluid to the}\\\text{piston into the direction}\\\text{of the piston movement}}}-F.
:::
A change in the kinetic energy of the piston over the interval $t\in[t_0,t_1]$ then becomes
:::{math}
\begin{aligned}
\frac{m_p}{2}\left(v_{p,1}^2-v_{p,0}^2\right)&=\int_{t_0}^{t_1}m_p\frac{dv_p}{dt}v_pdt=\int_{t_0}^{t_1}\left[-\bm{\hat{z}}\cdot\int_{A_p(t)}\bm{t}dA-F\right]v_pdt\\
&=-\int_{t_0}^{t_1}\int_{A_p(t)}\bm{v}\cdot\bm{t}dAdt-\int_{t_0}^{t_1}Fv_pdt,
\end{aligned}
:::
where the condition $\bm{v}|_{A_p}=v_p\bm{\hat{z}}$ for the fluid velocity at the piston boundary was used. Since the piston velocity at the beginning and at the end is zero, the change in its kinetic energy over the interval $t\in[t_0,t_1]$ vanishes. Consequently
:::{math}
\int_{t_0}^{t_1}Fv_pdt=-\int_{t_0}^{t_1}\int_{A_p(t)}\bm{v}\cdot\bm{t}dAdt=W.
:::
If the external force, throughout the interval $t\in[t_0,t_1]$, equals the force from the initial fluid equilibrium pressure, then 
:::{math}
F(t)=p_0A_p \quad \implies \quad \int_{t_0}^{t_1}Fv_pdt=p_0A_p\int_{t_0}^{t_1}v_pdt=p_0(V_1-V_0).
:::
The change in the fluids internal energy then equals 
:::{math}
:label: eq-delta-U-constant-p
(\Delta U)_{p_0}=(Q)_{p_0}-p_0(\Delta V)_{p_0}, 
:::
where the notation $(\cdot)_p$ refers to a process between two equilibrium states against a constant external force that equals the force from fluid's initial and final equilibrium pressure. In such process, the applied heat is divided between a change in the internal energy and volumetric expansion work against constant external pressure.

The initial and final states in the expreriments illustrated in {numref}`fig-heating-cylinder` are spatially homogenous equilibrium states, and the experiments can be carried out for arbitrary amounts of fluid mass. A homogenous macroscopic volume in thermal equilibrium one may describe in terms of intensive quantities as well. Defining heat added per unit mass as $q=Q/m$, the results from the two experiments can therefore be summarized as
:::{math}
:label: eq-delta-u-specific-constant-v-p
\begin{aligned}
(\Delta u)_v&=(q)_v,\\
(\Delta u)_p&=(q)_p-p(\Delta v)_p.
\end{aligned}
:::
Although the the experiment leading to these results was conducted specifically using a cylinder and a piston, the result applies to arbitrary geometries. General requirement is that the expansion happens against a constant external pressure which is required to match the initial equilibrium pressure of the fluid.

General flow processes between two equilibrium states do not happen at constant volume or against a constant external pressure. Instead, both volume and pressure of the final equilibrium state can differ from the initial state values. Nevertheless, the changes in the state quantities between two general equilibrium states can be constructed from the changes in sequential processes that happen at constant volume and against constant external pressure. To understand this, consider a general heating process between two equlibrium states
:::{math}
\begin{pmatrix}
T\\
p\\
v\\
u
\end{pmatrix} \underset{q}{\to} 
\begin{pmatrix}
T+\Delta T\\
p+\Delta p\\
v+\Delta v\\
u+\Delta u
\end{pmatrix}.
:::
Construct then a two-stage process that first heats the substance so that the external pressure is constant, and then heats the substance at constant volume
:::{math}
\begin{pmatrix}
T\\
p\\
v\\
u
\end{pmatrix}
\underset{(q)_p}{\to}
\begin{pmatrix}
T+(\Delta T)_p\\
p\\
v+(\Delta v)_p\\
u+(\Delta u)_p
\end{pmatrix}
\underset{(q)_{v+\Delta v}}{\to}
\begin{pmatrix}
T+(\Delta T)_p+(\Delta T)_{v+\Delta v}\\
p+(\Delta p)_{v+\Delta v}\\
v+(\Delta v)_p\\
u+(\Delta u)_p+(\Delta u)_{v+\Delta v}
\end{pmatrix}
:::

For the two-stage process to end up in the same state as the one-stage process, the total changes in the temperature and specific internal energy must satisfy
:::{math}
\begin{aligned}
\Delta T&=(\Delta T)_{v+\Delta v}+(\Delta T)_p,\\
\Delta u&=(\Delta u)_{v+\Delta v}+(\Delta u)_p,
\end{aligned}
:::
while $(\Delta p)_{v+\Delta v}=\Delta p$ and $(\Delta v)_{p}=\Delta v$. The total change in the specific internal energy can then be manipulated into
:::{math}
\begin{aligned}
\Delta u&=\frac{(\Delta u)_{v+\Delta v}}{(\Delta T)_{v+\Delta v}}(\Delta T)_{v+\Delta v}+\frac{(\Delta u)_p}{(\Delta T)_p}(\Delta T)_p\\
&=\frac{(\Delta u)_{v+\Delta v}}{(\Delta T)_{v+\Delta v}}\Delta T+\left[\frac{(\Delta u)_p}{(\Delta T)_p}-\frac{(\Delta u)_{v+\Delta v}}{(\Delta T)_{v+\Delta v}}\right]\frac{(\Delta T)_p}{(\Delta v)_p}\Delta v.
\end{aligned}
:::
Substituting {numref}`eq-delta-u-specific-constant-v-p`, one finds an expression for the change in the specific internal energy in a general process that is proportional to the changes in the temperature and the specific volume
:::{math}
:label: eq-delta-u-delta-T-delta-v
\Delta u=\frac{(q)_{v+\Delta v}}{(\Delta T)_{v+\Delta v}}\Delta T+\left[\left(\frac{(q)_p}{(\Delta T)_p}-\frac{(q)_{v+\Delta v}}{(\Delta T)_{v+\Delta v}}\right)\frac{(\Delta T)_p}{(\Delta v)_p}-p\right]\Delta v.
:::
This is the first clue that changes in specific internal energy between two equilibrium states could potentially be related purely to the fluid's state variables and changes in them. 

(sec-cp-cv)=
## <span class="elementary"></span> Specific heats
The second step towards the thermodynamics framework involves relating the heat applied during a process from one equilibrium state to another to the state variables and the changes in them. This is achieved with quantities referred to as specific heats.

When pure water is gradually heated from one equilibrium state to another at constant volume as in {numref}`fig-heating-cylinder-constant-v`, the temperature is observed to change as in {numref}`fig-heat-delta-T-isochoric`. Starting from the triple line $T=0.01^\circ\text{C}$ at the saturated liquid state ($v=0.001\,\text{m}^3/\text{kg}$), the temperature of the liquid water begins to smoothly increase in reaction to the added heat per unit mass. If the starting point for heating is shifted from the saturated liquid state towards the saturated vapor end of the triple line ($v=206\,\text{m}^3/\text{kg}$), the behaviour differs. The curve behaves first smoothly, then a sharp turn appears, after which the curve behaves smoothly again. The initial state for such curves lies in the liquid-vapor two-phase region, and the change in the curve behaviour corresponds to crossing either the saturated liquid or saturated vapor curve into the single phase region. Similar behaviour is observed for other pure substances as well.

::::{figure} ./figs/fig-heat-delta-T-isochoric.svg
:label: fig-heat-delta-T-isochoric
:align: center
:width: 100%
Water temperature when heated from temperature of $T=0.01^\circ\text{C}$ through subsequent equilibrium states close to each other that all share the same volume.
::::

If pure water is instead heated from one equilibrium state to another against a constant external pressure as in {numref}`fig-heating-cylinder-constant-p`, the temperature response to the applied heat per unit mass differs. As shown in {numref}`fig-heat-delta-T-isobaric`, for pressure values below that of the critical point, the temperature first increases as heat is added but then suddenly flattens out completely, before continuing to rise again. For pressure values above that of the critical point, the curve rises constantly instead, with no flat segment. The part of the curve before the flat segment corresponds to temperature rise in the liquid phase, the flat segment to the phase change from saturated liquid to saturated vapor that happens at constant temperature and pressure, and the rising curve after the flat segment to temperature rise in gaseous phase.

::::{figure} ./figs/fig-heat-delta-T-isobaric.svg
:label: fig-heat-delta-T-isobaric
:align: center
:width: 100%
Water temperature when heated from $T=0.01^\circ\text{C}$ through subsequent equilibrium states with constant pressure.
::::

::::{proof:example}
From {numref}`fig-heat-delta-T-isobaric` one may observe that it requires approximately $420\,\text{kJ}$ of heat to increase the temperature of $1\,\text{kg}$ of liquid water from $0^\circ\text{C}$ to $100^\circ\text{C}$ at a pressure of $1\,\text{bar}$. After the temperature of $100^\circ\text{C}$ has been achieved, boiling the $1\,\text{kg}$ of water takes approximately an additional $2260\,\text{kJ}$ of heat. 
::::

The temperature rise between two equilibrium states in single phase, either at common volume or against a constant external pressure, is characterized by the local slope of the curves in {numref}`fig-heat-delta-T-isochoric` and {numref}`fig-heat-delta-T-isobaric`. However, it is more appealing to consider the heat per unit mass one needs to increase the temperature of a substance by one Kelvin. Therefore the response to heating is described with the inverse of the local slope, which defines the specific heats
:::{math}
:label: eq-specific-heats-definitions
\begin{aligned}
c_v&=\lim_{(\Delta T)_v\to 0}\frac{(q)_v}{(\Delta T)_v},\\
c_p&=\lim_{(\Delta T)_p\to 0}\frac{(q)_p}{(\Delta T)_p}.
\end{aligned}
:::
Since the slopes of the curves in {numref}`fig-heat-delta-T-isochoric` and {numref}`fig-heat-delta-T-isobaric` are not constant, both $c_v$ and $c_p$ are functions of the fluid's thermodynamic state. They describe the heat required per unit temperature change under the specified constraint, and are not defined in the phase-change regions. Notably, the specific heats as such do not immediately provide the total heat applied to transition from one equlibrium state to another. Following {numref}`sec-energy-balance-between-equilibrium-states`, and considering again the two-stage process 
:::{math}
\begin{pmatrix}
T\\
p\\
v\\
u
\end{pmatrix}
\underset{(q)_p}{\to}
\begin{pmatrix}
T+(\Delta T)_p\\
p\\
v+(\Delta v)_p\\
u+(\Delta u)_p
\end{pmatrix}
\underset{(q)_{v+\Delta v}}{\to}
\begin{pmatrix}
T+(\Delta T)_p+(\Delta T)_{v+\Delta v}\\
p+(\Delta p)_{v+\Delta v}\\
v+(\Delta v)_p\\
u+(\Delta u)_p+(\Delta u)_{v+\Delta v}
\end{pmatrix},
:::
one finds that the total heat $q=(q)_{v+\Delta v}+(q)_p$ applied per unit mass in the two-stage process equals
:::{math}
:label: eq-q-delta-T-delta-v
q=\frac{(q)_{v+\Delta v}}{(\Delta T)_{v+\Delta v}}\Delta T+\left[\frac{(q)_p}{(\Delta T)_p}-\frac{(q)_{v+\Delta v}}{(\Delta T)_{v+\Delta v}}\right]\frac{(\Delta T)_p}{(\Delta v)_p}\Delta v.
:::
While the ratios ratios of heat increments to finite temperature increments are related to the specific heats, they become equal only at the limit of vanishing temperature change. A resolution to this issue is offered in the next section.

For water, the dependency of the specific heats $c_v$ and $c_p$ on the thermodynamic state variables are illustrated in {numref}`fig-cv-cp-H2O` in $v$-$T$ diagrams. One recognizes the isocontours of both $c_v$ and $c_p$ to be almost perfectly vertical in a region where temperature is high enough and water vapor is dilute enough (low density, high specific volume). This indicates that the specific heats in the ideal gas region approximately depend on temperature only. For gases, this is a commonly used approximation, and often even a constant value is sufficient over a large temperature range. The accurate values of the specific heats can be computed with both pyromat and coolprop libraries as in the {numref}`example-cv-cp-evaluation`.

::::{figure}
:label: fig-cv-cp-H2O
:align: center
:width: 100%

(fig-cv-H2O)=
:::{image} ./figs/fig-cv-H2O.svg
:alt: Isochoric specific heat for water.
:width: 80%
:::

(fig-cp-H2O)=
:::{image} ./figs/fig-cp-H2O.svg
:alt: Isobaric specific heat for water.
:width: 80%
:::

Isocontours of specific heats $c_v$ and $c_p$ for water in a $v$-$T$ diagram.
::::

(example-cv-cp-evaluation)=
::::{proof:example}
The specific heats can be computed with both the pyromat and coolprop libraries. The script below serves as a demonstration:
```{literalinclude} python/example-cv-cp-evaluation.py
:language: python
:start-line: 0
:end-line: 35
:linenos:
```
At the requested state point both pyromat and coolprop return $c_v=2.23\,\text{kJ}/\text{kg}/\text{K}$ and $c_p=4.00\,\text{kJ}/\text{kg}/\text{K}$. The values can be confirmed from {numref}`fig-cv-cp-H2O`.
::::

## <span class="elementary"></span> Quasistatic processes and preliminary differential forms for specific internal energy and heat
The expressions {numref}`eq-delta-u-delta-T-delta-v` and {numref}`eq-q-delta-T-delta-v` derived in {numref}`sec-energy-balance-between-equilibrium-states` and {numref}`sec-cp-cv` relate the change in specific internal energy between two equilibrium and the heat needed for a specific process between such equilibrium states to corresponding changes in temperature and specific volume. The propotionality coefficients in the expressions unfortunately involve ratios of finite heat increments to finite temperature increments that are not expressible with state variables as such. The specific heats are the limiting values of these ratios when the temperature increments vanish. The third step towards the thermodynamic framework is therefore to construct a sequence of increasingly small changes between equilibrium states. In the limit that the sequential changes become infinitesimal, the change in specific internal energy and the associated heat can then be expressed as line integrals involving only the specific heats and local changes in the state variables.

Consider a material volume of fluid subjected to a sequence of processes, each beginning and ending in a stationary and spatially homogeneous equilibrium state. The ending equilibrium state of each process sequence serves as the initial equilibrium state for the next according to
:::{math}
\begin{pmatrix}
T_0\\
p_0\\
v_0\\
u_0
\end{pmatrix} \underset{q_0}{\to} \dots \underset{q_{i-1}}{\to}
\begin{pmatrix}
T_i\\
p_i\\
v_i\\
u_i
\end{pmatrix}
\underset{q_{i}}{\to}
\begin{pmatrix}
T_{i+1}\\
p_{i+1}\\
v_{i+1}\\
u_{i+1}
\end{pmatrix}
\underset{q_{i+1}}{\to} \dots \underset{q_{N-1}}{\to}
\begin{pmatrix}
T_N\\
p_N\\
v_N\\
u_N
\end{pmatrix},
:::
until the final equilibrium state is reached. Each process between two successive equilibrium states, denoted by $i$ and $i+1$, is constructed in two stages. First, the substance is heated or cooled against a constant external pressure $p_i$. Second, it is heated or cooled at constant volume $v_{i+1}$. Therefore, for each sequence, the two-stage process is following
:::{math}
\begin{pmatrix}
T_i\\
p_i\\
v_i\\
u_i
\end{pmatrix}
\underset{(q)_{p_i}}{\to}
\begin{pmatrix}
T_i+(\Delta T)_{p_i}\\
p_i\\
v_i+(\Delta v)_{p_i}\\
u_i+(\Delta u)_{p_i}
\end{pmatrix}
\underset{(q)_{v_i+\Delta v_i}}{\to}
\begin{pmatrix}
T_i+(\Delta T)_{p_i}+(\Delta T)_{v_i+\Delta v_i}\\
p_i+(\Delta p)_{v_i+\Delta v_i}\\
v_i+(\Delta v)_{p_i}\\
u_i+(\Delta u)_{p_i}+(\Delta u)_{v_i+\Delta v_i}
\end{pmatrix}
=
\begin{pmatrix}
T_{i+1}\\
p_{i+1}\\
v_{i+1}\\
u_{i+1}
\end{pmatrix}.
:::
<span style="color: red;"> Add here a visualization of the longer process with each sequence constructed from a two-stage process.</span>
This construction is identical to the two-stage process introduced in {numref}`sec-energy-balance-between-equilibrium-states`, and therefore the relations {numref}`eq-delta-u-delta-T-delta-v` and {numref}`eq-q-delta-T-delta-v` apply to every successive pair of equilibrium states.
The total changes in temperature and specific internal energy and the accumulated heat over the entire sequence are obtained by adding the corresponding changes and accumulations between successive equilibrium states
:::{math}
\begin{aligned}
\Delta T&=\sum_{i=0}^{N-1}\Delta T_i=\sum_{i=0}^{N-1}\left[(\Delta T)_{v_i+\Delta v_i}+(\Delta T)_{p_i}\right],\\
\Delta u&=\sum_{i=0}^{N-1}\Delta u_i=\sum_{i=0}^{N-1}\left[(\Delta u)_{v_i+\Delta v_i}+(\Delta u)_{p_i}\right],\\
q&=\sum_{i=0}^{N-1}q_i=\sum_{i=0}^{N-1}\left[(q)_{v_i+\Delta v_i}+(q)_{p_i}\right],
\end{aligned}
:::
while the changes in specific volume and pressure during any of the two-stage steps satisfy
:::{math}
\begin{aligned}
(\Delta v)_{p_i}&=\Delta v_i,\\
(\Delta p)_{v_i+\Delta v_i}&=\Delta p_i.
\end{aligned}
:::
Applying then {numref}`eq-delta-u-delta-T-delta-v` and {numref}`eq-q-delta-T-delta-v` to each successive pair of equilibrium states gives the Riemann sums for accumulated heat per unit mass and change in the specific internal energy
:::{math}
\begin{aligned}
q&=\sum_{i=0}^{N-1}\left[\frac{(q)_{v_i+\Delta v_i}}{(\Delta T)_{v_i+\Delta v_i}}\Delta T_i+\left(\frac{(q)_{p_i}}{(\Delta T)_{p_i}}-\frac{(q)_{v_i+\Delta v_i}}{(\Delta T)_{v_i+\Delta v_i}}\right)\frac{(\Delta T)_{p_i}}{(\Delta v)_{p_i}}\Delta v_i\right],\\
\Delta u&=q-\sum_{i=0}^{N-1}p_i\Delta v_i.
\end{aligned}
:::
Now consider a sequence of increasingly refined constructions in which the maximum change in the state variables between successive equilibrium states approaches zero. <span style="color: red;"> Add here an illustration how the process approaches a smooth process.</span> In particular, the temperature changes during both stages and the changes in specific volume approach zero. The ratios appearing in the summation consequently approach the specific heats and the local derivative of temperature with respect to specific volume at constant pressure:
:::{math}
\begin{aligned}
\frac{(q)_{p_i}}{(\Delta T)_{p_i}}&\to c_p, 
&\frac{(q)_{v_i+\Delta v_i}}{(\Delta T)_{v_i+\Delta v_i}}, &\to c_v, 
&\frac{(\Delta T)_{p_i}}{(\Delta v)_{p_i}}&\to\left(\frac{\partial T}{\partial v}\right)_p
\end{aligned}
:::
Although the individual contributions approach zero, their accumulated sums remain finite. The Riemann sums for the accumulated heat per unit mass and the change in specific internal energy therefore becomes line integrals along a continuous curve $C$ of equilibrium states
:::{math}
\begin{aligned}
q&=\int_C\left[c_vdT+(c_p-c_v)\left(\frac{\partial T}{\partial v}\right)_pdv\right]\\
\Delta u&= q-\int_Cpdv 
\end{aligned}
:::
Similarly, the accumulated changes in pressure, temperature and specific volume become the line integrals
:::{math}
\Delta p=\int_C dp, \quad \Delta T=\int_C dT, \quad \Delta v=\int_C dv,
:::
where the differentials $dv$, $dp$, and $dT$ are related through the equilibrium equation of state the way discussed in {numref}`sec-beta-kappa`
:::{math}
dv=v\beta_pdT-v\kappa_Tdp.
:::
A process described by a continuous curve of equilibrium states is referred to as a *quasistatic process*. It represents an idealization in which the substance passes through a continuous succession of equilibrium states. Such a process can be approximated experimentally by sufficiently slow changes in the external conditions, allowing the substance to remain close to equilibrium throughout the process. An example of such an experimental arrangement is illustrated in {numref}`fig-quasistatic-process`. 
:::{figure} ./figs/fig-quasistatic-process.svg
:label: fig-quasistatic-process
:align: center
:width: 90%
Sand is slowly poured from a beaker onto the piston-like lid of a cylinder containing a substance, gradually increasing the external load. Heating or cooling may be applied simultaneously. If the loading and heating or cooling are sufficiently gradual, the substance remains close to mechanical and thermodynamic equilibrium, with nearly uniform pressure and only small spatial variations in its thermodynamic state.
::::

The accumulated heat per unit mass and the change in the specific internal energy are line integrals of the differential forms
:::{math}
\begin{aligned}
\delta q&=c_vdT+(c_p-c_v)\left(\frac{\partial T}{\partial v}\right)_pdv,\\
\delta u&=\delta q-pdv.
\end{aligned}
:::
Both are mathematical objects that only exist on a manifold of equilibrium states. A careful investigation of the line integrals $\int_C\delta q$ and $\int_C pdv$ shows their values to depend on the choice of the curve $C$ but the value of their difference $\int_C(\delta q-pdv)$ to depend only on the end points of the curve $C$. Consequently, mathematics tells that the differential $\delta u$ is in fact a total differential $du$, which establishes the specific internal energy to be a function of the states variables $u=u(v,T)$. The details of this realization are provided in the intermediate {numref}`sec-path-dependency` for those interested.

With the specific energy a function of the state variables, it's total differential becomes
:::{math}
du=\left(\frac{\partial u}{\partial T}\right)_vdT+\left(\frac{\partial u}{\partial v}\right)_Tdv
:::
As this must equal $du=\delta q-pdv$ one finds the following expressions for the partial derivatives of the specific internal energy
:::{math}
\left(\frac{\partial u}{\partial T}\right)_v=c_v, \qquad \left(\frac{\partial u}{\partial v}\right)_T=(c_p-c_v)\left(\frac{\partial T}{\partial v}\right)_p-p,
:::
that can be evaluated with known experimental data. The closure problem of the fluid equations {numref}`eq-fluid-equations` in now effectively resolved. The equilibrium equation of state can be use for the pressure in appearing in the stress tensor, and the material derivative of specific internal energy can be expressed
:::{math}
\begin{aligned}
\rho\frac{Du}{Dt}&=\rho\left(\frac{\partial u}{\partial T}\right)_v\frac{DT}{Dt}+\rho\left(\frac{\partial u}{\partial\rho}\right)_T\frac{D\rho}{Dt}\\
&=\rho\left(\frac{\partial u}{\partial T}\right)_v\frac{DT}{Dt}-\left(\frac{\partial u}{\partial v}\right)_T\frac{1}{\rho}\frac{D\rho}{Dt}
\end{aligned}
:::
Since $(\partial u/\partial T)_v$ and $(\partial u/\partial v)_T$ are expressible in terms of $c_v$, $c_p$, $p$, and $\beta_p$ that are functions of $T$ and $v$ (or equivalently of $\rho$), substituting the fluid equations for density and specific internal energy provides a partial differential equation for temperature.

(sec-path-dependency)=
## <span class="intermediate"></span> Path dependency of heat and volumetric work, internal energy as a state function






