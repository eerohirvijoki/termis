---
numbering:
  enumerator: "4.%s"
  heading_1: true
  heading_2: true
  heading_3: true
---

# 4 Thermodynamic closure
This chapter establishes the thermodynamic framework that culminates in the Helmholtz and Gibbs free energy functions $f$ and $g$ for pure substances. Once these potential functions are known in terms of their natural variables, the remaining thermodynamic properties can be obtained through differentiation. The framework provides the theoretical foundation for thermodynamic property libraries such as pyromat and coolprop. Moreover, the resulting differential relations for the specific internal energy $u$, enthalpy $h$, and entropy $s$ in terms of the fluid's state variables temperature $T$, density $\rho$ or specific volume $v$, and pressure $p$ provide the thermodynamic closure required by the fluid equations. Consequently, fluid equations for temperature and specific entropy are found and the second law of thermodynamics established. Later, the resulting theory is put to work to derive convenient engineering relations for various devices. The positioning of this chapter within the overall roadmap is illustrated in {numref}`fig-roadmap-chap-04`.

:::{figure} ./figs/fig-roadmap-chap-04.svg
:label: fig-roadmap-chap-04
:align: center
:width: 100%
The positioning of the chapter content with respect to the roadmap.
:::

The modern underpinning of thermodynamics is statistical mechanics. In classical mechanics, the state of a system is determined by tracking the individual motion of all its particles. To describe properties of macroscopic systems such as fluids, this approach becomes impractical due to the sheer number of particles involved. As a resolution, statistical mechanics describes matter in thermal equilibrium in terms of macroscopic variables such as volume and temperature, while accounting for the underlying particle interactions through a statistical description.

The theory of statistical mechanics is built around three commonly used ensembles, each corresponding to a particular set of characterizing macroscopic variables and physical constraints. A microcanonical ensemble describes a system with a fixed number of particles, volume, and energy, essentially an isolated system that does not exchange particles or energy with its surroundings. The ensemble itself comprises all possible system states consistent with the constraints, with each state assumed equally likely. A system state in this context is a list of position and momentum vectors of all the particles in the system, and potentially of other degrees of freedom, such as the rigid rotation tensor for many-atomic molecules. A canonical ensemble describes a system with a fixed number of particles and volume that is in thermal contact with its surroundings at a specified temperature, essentially a closed system allowed to exchange energy with its surroundings. Its possible system states can have different energies, and each state is assigned a probability that depends on the state energy and the system temperature. The third, the grand canonical ensemble, also allows the number of particles to vary, describing a system that can exchange both energy and particles with its surroundings. 

The striking result of statistical mechanics is that each ensemble provides a function that encodes the underlying physics of the individual particles in terms of the macroscopic variables defining the ensemble. These functions, and their differentials, provide the fundamental relation between the macroscopic thermodynamic properties of the system. For the core path, this central result from statistical mechanics is taken as the starting point for thermodynamics. For those interested, the intermediate and advanced sections illustrate also how this central result is derived.

## Learning goals

The learning goals for this chapter are listed below. The goals to support the core path include the following.

- <span class="elementary"></span> This a learning goal on the core path.

The goals to support the intermediate and advanced paths are:

- <span class="intermediate"></span> This is an intermediate learning goal.

- <span class="advanced"></span> This is an advanced learning goal.


## <span class="elementary"></span> Differential forms and line integrals
The issue with the fluid equations identified in {numref}`sec-fluid-summary` is that they require a relation of the form $u=u(T,\rho)$ for the specific internal energy before a closed set of partial differential equations is obtained. Without one, there are fewer equations than fields needed to evaluate them. Energy is not a directly observable or measurable quantity, though. Fortunately, the changes of it usually are. A change in a function $u(T,\rho$) from state $(T_0,\rho_0)$ to state $(T_1,\rho_1)$ can be computed as the line integral
:::{math}
u(T_1,\rho_1)=u(T_0,\rho_0)+\int_Cdu,
:::
with $C$ being a curve in the space of the state variables and $du$ a total differential of the function $u$. In terms of $T$ and $v$ as the chosen variables, the total differential becomes
:::{math}
du=\left(\frac{\partial u}{\partial T}\right)_v dT+\left(\frac{\partial u}{\partial v}\right)_Tdv,
:::
and the curve $C=(v,T)$ is a continuous set of connected points in a $v$-$T$ diagram. If both $(\partial u/\partial T)_v$ and $(\partial u/\partial v)_T$ along such curve can be computed from measurable state variables, then the line integral can be evaluated, and the the function $u(T,v)$ constructed from many such line integrals with respect to a single fixed reference point value. To address this issue properly, one uses results from statistical mechanics.


(sec-what-is-missing)=
## <span class="elementary"></span> What is missing from a relation for internal energy?

For a fixed amount of a pure, simple compressible substance in thermodynamic equilibrium, statistical mechanics provides an equation known as the fundamental relation
:::{math}
:label: eq-fundamental-relation-du
du=Tds-pdv.
:::
It relates the state function specific internal energy $u$, the state variables temperature $T$, pressure $p$, and specific volume $v$ to another state function $s$ called specific entropy. Like the entire fundamental relation, entropy has a statistical mechanics origin. At first it might seem that by adopting this statistical mechanics result, one has only made the situation worse for finding an expression for the specific internal energy in terms of the state variables. After all, the fundamental relation contains a completely new and undetermined state function, the specific entropy $s$. The contrary is true, though. The form of the fundamental relation binds internal energy and entropy together in a way which leads to an expression for the derivative $(\partial u/\partial v)_T$ in terms of the state variables, leaving only the derivative $(\partial u/\partial T)_v$ unknown.

To see this, subtract the total differential $d(Ts)=Tds+sdT$ from both sides of the fundamental relation {numref}`eq-fundamental-relation-du` to arrive at
:::{math}
d(u-Ts)=-sdT-pdv.
:::
Since the left side remains a total differential, it defines a function $f=u-Ts$ of the state variables, referred to as the Helmholtz specific free energy. Like the fundamental relation and entropy, Helmholtz free energy has a statistical mechanics origin, and an important one at that. Since the right side contains the differentials $dT$ and $dv$, the natural variables of the function $f$ are $T$ and $v$, meaning
:::{math}
\begin{aligned}
df&=\left(\frac{\partial f}{\partial T}\right)_vdT+\left(\frac{\partial f}{\partial v}\right)_Tdv\\
&=-sdT-pdv.
\end{aligned}
:::
This implies that the specific entropy and pressure can be interpreted as functions of temperature and specific volume, and that they relate to the derivatives of the function $f$ via
:::{math}
s=-\left(\frac{\partial f}{\partial T}\right)_v,\qquad
p=-\left(\frac{\partial f}{\partial v}\right)_T.
:::
Assuming the function $f$ to be twice differentiable, the second derivatives of it are exchangable in order, and one finds an expression for the $v$-derivative of $s$ in terms of state variables
:::{math}
\left(\frac{\partial s}{\partial v}\right)_T=-\frac{\partial}{\partial v}\frac{\partial f}{\partial T}=-\frac{\partial}{\partial T}\frac{\partial f}{\partial v}=\left(\frac{\partial p}{\partial T}\right)_v.
:::
Addressing then again the fundamental relation {numref}`eq-fundamental-relation-du`, while taking $u$ and $s$ to be functions of $T$ and $v$, one finds that the derivatives of $u$ and $s$ are related
:::{math}
\left.
\begin{aligned}
du&=\left(\frac{\partial u}{\partial T}\right)_vdT+\left(\frac{\partial u}{\partial v}\right)_Tdv\\
ds&=\left(\frac{\partial s}{\partial T}\right)_vdT+\left(\frac{\partial s}{\partial v}\right)_Tdv\\
\end{aligned}
\right\}
\underset{du=Tds-pdv}{\implies}
\left\{
\begin{aligned}
\left(\frac{\partial u}{\partial T}\right)_v&=T\left(\frac{\partial s}{\partial T}\right)_v\\
\left(\frac{\partial u}{\partial v}\right)_T&=T\left(\frac{\partial s}{\partial v}\right)_T-p
\end{aligned}\right.
:::
The existence of the fundamental relation and the specific entropy therefore lead to an expression for the $v$-derivative of $u$ that is expressible in terms of state variables only
:::{math}
:label: eq-du-dv-T
\left(\frac{\partial u}{\partial v}\right)_T=T\left(\frac{\partial p}{\partial T}\right)_v-p.
:::
This observation solves one half of the original puzzle. The second half, an expression for $(\partial u/\partial T)_v$ is found by considering how a material volume reacts to heating. Before that, an additional revelation can be made concerning the fundamental relation.

Temperature and specific volume are not the only options available to represent a thermodynamic state. Outside the two-phase liquid-vapor region, temperature and pressure could be chosen as well. From a practical perspective they often are more convenient than temperature and specific volume. It may be easier to place a force censor into a fluid than to weigh the fluid and calculate its volume, especially in applications where the fluid is moving. To change variables into $T$ and $p$, add a total differential $d(pv-Ts)$ to both sides of the fundamental relation {numref}`eq-fundamental-relation-du`. This results in
:::{math}
d(u+pv-Ts)=-sdT+vdp.
:::
Since the left side remains a total differential, it now defines a function $g=u+pv-Ts$ with respect to natural state variables $T$ and $p$. The function $g$ is referred to as the Gibbs specific free energy, and has statistical mechanics origin, though not quite as elementary as the Helmholtz energy $f$. The differential of $g$ satisfies
:::{math}
\begin{aligned}
dg&=\left(\frac{\partial g}{\partial T}\right)_pdT+\left(\frac{\partial g}{\partial p}\right)_Tdp\\
&=-sdT+vdp,
\end{aligned}
:::
and implies that entropy and specific volume can be treated as functions of temperature and pressure that relate to the function $g$ via its derivatives
:::{math}
s=-\left(\frac{\partial g}{\partial T}\right)_p,\qquad v=\left(\frac{\partial g}{\partial p}\right)_T.
:::
Assuming $g$ to be twice differentiable, the exchange of second derivatives in then implies
:::{math}
:label: eq-ds-dp-T
\left(\frac{\partial s}{\partial p}\right)_T=-\frac{\partial}{\partial p}\frac{\partial g}{\partial T}=-\frac{\partial}{\partial T}\frac{\partial g}{\partial p}=-\left(\frac{\partial v}{\partial T}\right)_p.
:::
To find how $u$ is related to $s$ in the $T$-$p$ coordinates, add a total differential $d(pv)$ to the fundamental relation {numref}`eq-fundamental-relation-du` to arrive at
:::{math}
d(u+pv)=Tds+vdp.
:::
The left side now defines a new state function $h=u+pv$, referred to as specific enthalpy, a sister quantity to the specific internal energy. Choosing to represent the specific enthalpy and entropy with the state variables $T$ and $p$, one finds
:::{math}
\left.
\begin{aligned}
dh&=\left(\frac{\partial h}{\partial T}\right)_pdT+\left(\frac{\partial h}{\partial p}\right)_Tdp\\
ds&=\left(\frac{\partial s}{\partial T}\right)_pdT+\left(\frac{\partial s}{\partial p}\right)_Tdp\\
\end{aligned}
\right\}
\underset{dh=Tds+vdp}{\implies}
\left\{
\begin{aligned}
\left(\frac{\partial h}{\partial T}\right)_p&=T\left(\frac{\partial s}{\partial T}\right)_p\\
\left(\frac{\partial h}{\partial p}\right)_T&=T\left(\frac{\partial s}{\partial p}\right)_T+v
\end{aligned}\right.
:::
and the equation {numref}`eq-ds-dp-T` then implies 
:::{math}
:label: eq-dh-dp-T
\left(\frac{\partial h}{\partial p}\right)_T=v-T\left(\frac{\partial v}{\partial T}\right)_p.
:::
Since the specific internal energy can be written $u=h-pv$, its differential in the $T$ and $p$ variables becomes
:::{math}
\begin{aligned}
du&=dh-pdv-vdp\\
&=\left[\left(\frac{\partial h}{\partial T}\right)_p-p\left(\frac{\partial v}{\partial T}\right)_p\right]dT+\left[\left(\frac{\partial h}{\partial p}\right)_T-p\left(\frac{\partial v}{\partial p}\right)_T-v\right]dp\\
&=\left(\frac{\partial u}{\partial T}\right)_pdT+\left(\frac{\partial u}{\partial p}\right)_Tdp
\end{aligned}
:::
Since $(\partial h/\partial p)_T$ is known in terms of state variables, the only unknown left is $(\partial h/\partial T)_p$. This one, too, can be determined by considering how a material volume reacts to heating.

Here the fundamental relation {numref}`eq-fundamental-relation-du` necessary for the mathematical manipulations was assumed given and stated to originate from statistical mechanics. For those interested in how the fundamental relation is arrived at, the intermediate {numref}`sec-statistical-distribution` first provides a motivation for the statistical study of equilibrium properties, after which the advanced {numref}`sec-fundamental-relation` illustrates the derivation of the fundamental relation. Those interested in following only the core path may jump over these two sections and continue with {numref}`sec-energy-balance-between-equilibrium-states`.


(sec-statistical-distribution)=
## <span class="intermediate"></span> Distribution of microscopic states in thermodynamic equilibrium

The motion of atoms in ordinary fluids can often be approximated using classical Newtonian mechanics. In such a case, the position $\bm{x}_i$ and the velocity $\bm{v}_i$ of an atom $i$ of mass $m_i$ are assumed to evolve according to the ordinary differential equations

:::{math}
:label: eq-microscopic-equations
\begin{aligned}
\frac{d\bm{x}_i}{dt}&=\bm{v}_i,\\
m_i\frac{d\bm{v}_i}{dt}&=\bm{F}_i,
\end{aligned}
:::

where $\bm{F}_i=-\nabla_{\bm{x}_i}\Phi$ is the force exerted on atom $i$ by the other atoms. The potential energy function $\Phi(\bm{x}_1,\ldots,\bm{x}_N)$ depends on the positions of all atoms and accounts for their interactions. Although the mechanical treatment is classical, the potential energy function and the forces resulting from it implicitly account for the underlying electronic structure of matter.

When a large enough collection of atoms is studied according to their microscopic equations of motion {numref}`eq-microscopic-equations` for a long enough time in the absence of external perturbations, the velocities of the atoms are observed to distribute in a particular way. This is illustrated in {numref}`gif-maxwell-boltzmann-3d` with a simulation of identical hard spheres in a box. In the simulation, the spheres are allowed to move along straight paths apart from the occasional elastic collisions with each other and the walls of the box. Even if each sphere at the beginning of the simulation is given exactly the same velocity vector, the collisions ultimately scatter the velocities of the spheres, and the histogram of sphere speeds approaches a particular distribution, fluctuating around an equilibrium. Furthermore, the larger the number of spheres in the simulated box, the smaller the relative fluctuations in the speed histogram become.

:::{figure} ./gifs/maxwell_boltzmann_3d.gif
:label: gif-maxwell-boltzmann-3d
:width: 100%
Simulation of identical hard spheres in a box, resembling atoms of an idealized monoatomic gas. The colors indicate the instantaneous speeds of the spheres. Over time, the histogram of sphere speeds relaxes towards the theoretical equilibrium distribution.
:::

For classical atoms with the kinetic energy $\frac{1}{2}m_i v^2$, the theoretical equilibrium speed distribution is given by the Maxwell-Boltzmann distribution. The probability of finding an atom of mass $m_i$ within a speed interval $[v,v+dv]$ is

:::{math}
:label: eq-maxwell-boltzmann-speed
P(v)\,dv =
\left(\frac{m_i}{2\pi k_BT}\right)^{3/2}
4\pi v^2
\exp\left(-\frac{m_iv^2}{2k_BT}\right)dv,
:::

where $T$ is the temperature of the equilibrium collection of atoms and $k_B=1.380649\times10^{-23}\,\text{J/K}$ is the Boltzmann constant. The product $k_BT$ has units of energy, and the temperature controls the width of the distribution as illustrated in {numref}`fig-maxwell-boltzmann-speed-distribution`.

:::{figure} ./figs/fig-maxwell-boltzmann-speed-distribution.svg
:label: fig-maxwell-boltzmann-speed-distribution
:align: center
:width: 80%
The Maxwell-Boltzmann speed distribution for argon atoms at equilibrium at different temperatures.
:::

The speed distribution {numref}`eq-maxwell-boltzmann-speed` describes the probability of finding a classical atom with a speed between $v$ and $v+dv$. However, in equation {numref}`eq-microscopic-equations`, the classical state of an atom is described by its velocity $\bm{v}$ instead of its speed $v=|\bm{v}|$. In addition, the position $\bm{x}$ is needed to describe the complete state of the atom.
The connection between the speed and velocity distributions follows from the volume element in velocity space. In spherical velocity coordinates, the differential volume element is
:::{math}
d^3\bm{v}=v^2\sin\theta\,dv\,d\theta\,d\phi.
:::
In an equilibrium system without a preferred direction of motion, the velocity distribution can be assumed isotropic. Consequently, the probability of finding an atom with a velocity vector in a differential velocity space volume element $d^3\bm{v}$ centered around $\bm{v}$ is given by the Maxwell-Boltzmann velocity distribution
:::{math}
:label: eq-maxwell-boltzmann-velocity
P(\bm{v})\,d^3\bm{v} =
\left(\frac{m_i}{2\pi k_BT}\right)^{3/2}
\exp\left(-\frac{m_i|\bm{v}|^2}{2k_BT}\right)d^3\bm{v}.
:::
Integrating this distribution over the velocity angles gives the speed distribution {numref}`eq-maxwell-boltzmann-speed`. The factor $4\pi v^2$ present in the speed distribution arises from the angular integration of the differential velocity space volume element while the exponential term containing the kinetic energy of the atom normalized against the temperature is present in both distributions.

In a collection of many atoms, the probability of finding a particular atom 1 within a velocity space volume $d^3\bm{v}_1$ around $\bm{v}_1$ and a particular atom 2 within a volume $d^3\bm{v}_2$ around $\bm{v}_2$ might at first be thought of as the joint probability
:::{math}
P(\bm{v}_1)P(\bm{v}_2)\,d^3\bm{v}_1d^3\bm{v}_2.
:::
However, the atoms interact through the forces between them, and their microscopic states are therefore not generally independent. To account for these interactions, the positions and velocities of all atoms must be considered simultaneously. The microscopic state of a collection of $N$ atoms is then described by the state vector
:::{math}
\bm\Gamma =
(\bm{x}_1,\ldots,\bm{x}_N,\bm{p}_1,\ldots,\bm{p}_N),
:::
where $\bm{p}_i=m_i\bm{v}_i$ is the momentum of atom $i$. The state vector defines a point in a $6N$-dimensional phase space, with the differential volume element being
:::{math}
d\bm\Gamma=d^3\bm{x}_1\ldots d^3\bm{x}_N d^3\bm{p}_1\ldots d^3\bm{p}_N.
:::
If the collection of atoms described by the state vector $\bm{\Gamma}$ is kept in a fixed volume $V$ and allowed to exchange energy with its surroundings at a fixed temperature $T$, its equilibrium distribution is given by the canonical distribution. The probability of finding the collection of atoms in a differential phase space volume element $d\bm\Gamma$ around the state vector $\bm\Gamma$ is then
:::{math}
:label: eq-canonical-distribution
P(\bm\Gamma)\,d\bm\Gamma=\frac{\exp\left(-\frac{H(\bm\Gamma)}{k_BT}\right)d\bm{\Gamma}}{\int_{V^N}\int_{(\mathbb{R}^{3})^N}\exp\left(-\frac{H(\bm\Gamma)}{k_BT}\right)d\bm{\Gamma}},
:::
where the integration $\int_{V^N}\int_{(\mathbb{R}^{3})^N}$ refers to spatial integration over the volume $V$ and momentum integration over the entire $\mathbb{R}^3$ for each of the $N$ atoms. The function $H_N$ in the distribution is the Hamiltonian, representing the total energy of the atoms in the collection
:::{math}
H(\bm\Gamma)=\sum_{i=1}^{N}\frac{|\bm{p}_i|^2}{2m_i}+\Phi(\bm{x}_1,\ldots,\bm{x}_N).
:::
While the the propability distribution {numref}`eq-canonical-distribution` may appear intimidating, it is only the generalization of the Maxwell-Boltzmann velocity distribution to account for the interaction between the atoms.


The normalization factor used in the canonical distribution {numref}`eq-canonical-distribution` finally provides the canonical partition function
:::{math}
:label: eq-canonical-partition-function
Z(T,V)=\frac{1}{N!h^{3N}}\int_{V^N}\int_{(\mathbb{R}^{3})^N}\exp\left(-\frac{H(\bm\Gamma)}{k_BT}\right)\,d\bm{\Gamma},
:::
where $h$ is Planck's constant. The factor $N!$ accounts for the indistinguishability of identical atoms, while $h^{3N}$ provides the conventional phase-space normalization, making the partition function dimensionless. In terms of the partition function, the canonical distribution can be written
:::{math}
P(\bm{\Gamma})=\frac{\exp\left(-\frac{H(\bm{\Gamma})}{k_BT}\right)}{Z(T,V) N!h^{3N}}
:::
The partition function depends on the number of atoms, the temperature, the volume and the potential energy function describing their interactions. It contains the statistical description of equilibrium microscopic physics of a material volume and provides the foundation from which the fundamental relation and the rest of the thermodynamic framework is derived.

(sec-fundamental-relation)=
## <span class="advanced"></span> Derivation of the fundamental relation

The canonical partition function {numref}`eq-canonical-partition-function` motivated in {numref}`sec-statistical-distribution` has depends on temperature and volume in a way that enables derivation of the fundamental relation and leads to the statistical definitions of entropy, internal energy, and pressure. To see how such results emerge, one starts by computing the derivatives of the partition function. 

Since temperature in the partition function appears only inside the integral, differentiation with respect to it can be taken inside the integral and results in
:::{math}
\begin{aligned}
\left(\frac{\partial Z}{\partial T}\right)_V&=\frac{1}{N!h^{3N}}\int_{V^N}\int_{(\mathbb{R}^{3})^N}\frac{\partial}{\partial T}\exp\left(-\frac{H(\bm\Gamma)}{k_BT}\right)\,d\bm{\Gamma}\\
&=\frac{1}{k_BT^2}\frac{1}{N!h^{3N}}\int_{V^N}\int_{(\mathbb{R}^{3})^N}H(\bm{\Gamma})\exp\left(-\frac{H(\bm\Gamma)}{k_BT}\right)\,d\bm{\Gamma}.
\end{aligned}
:::
Dividing the above expression with the partition function enables one to identify the presence of the canonical distribution
:::{math}
\begin{aligned}
\frac{1}{Z}\left(\frac{\partial Z}{\partial T}\right)_V&=\frac{1}{k_BT^2}\frac{\int_{V^N}\int_{(\mathbb{R}^{3})^N}H(\bm{\Gamma})\exp\left(-\frac{H(\bm\Gamma)}{k_BT}\right)\,d\bm{\Gamma}}{\int_{V^N}\int_{(\mathbb{R}^{3})^N}\exp\left(-\frac{H(\bm\Gamma)}{k_BT}\right)\,d\bm{\Gamma}}\\
&=\frac{1}{k_BT^2}\int_{V^N}\int_{(\mathbb{R}^{3})^N}H(\bm{\Gamma})P(\bm{\Gamma})d\bm{\Gamma}.
\end{aligned}
:::
The integral term on the right is the statistical expectation value for the system's microscopic total energy $H$, and provides the definition for the equilibrium internal energy
:::{math}
U=\int_{V^N}\int_{(\mathbb{R}^{3})^N}H(\bm{\Gamma})P(\bm{\Gamma})d\bm{\Gamma}.
:::
The internal energy $U$ can therefore be expressed in terms of the temperature derivative of the logarihm of the partition function
:::{math}
U=k_BT^2\frac{1}{Z}\left(\frac{\partial Z}{\partial T}\right)_V=k_BT^2\left(\frac{\partial \ln Z}{\partial T}\right)_V.
:::

Calculating the derivative of the partition function with respect to volume is more involved for part of the integration domain for the function is the spatial volume $V$ itself. To carry it out, one uses a particular mathematical trick made famous by the late Richard Feynman. Instead of trying to calculate the volume derivative directly, one introduces a parameter-dependent volume $V(\epsilon)$ that coincides with the original volume at $\epsilon=0$, meaning $V(0)=V$. The trick is that the missing volume derivative is then obtained by calculating the $\epsilon$-derivative at $\epsilon=0$ and using the chain rule of differentiation
:::{math}
\frac{dZ(T,V(\epsilon))}{d\epsilon}\Big|_{\epsilon=0}=\left(\frac{\partial Z}{\partial V}\right)_T\frac{dV_\epsilon}{d\epsilon}\Big|_{\epsilon=0}.
:::
At first, the trick of introducing a parameter-dependent volume might seem to lead nowhere. The volume $V(\epsilon)$ in the partition function $Z(T,V(\epsilon))$ is still appearing as the spatial integration domain for each atom 
:::{math}
Z(T,V(\epsilon))=\frac{1}{N!h^{3N}}\int_{V(\epsilon)^N}\int_{(\mathbb{R}^{3})^N}\exp\left(-\frac{H(\bm\Gamma)}{k_BT}\right)\,d\bm{\Gamma}.
:::
However, if the parameter-depedendent volume $V(\epsilon)$ is chosen to result from artificial flow along a vector field $\bm{u}$, the situation becomes analogous to differentiating time-dependent integrals over material volumes. Instead of time, though, the parameter of interest is $\epsilon$. In such case, one may apply the Leibniz integral differentiation formula to take the $\epsilon$-derivative of $Z(T,V(\epsilon))$ inside the integral. The appropriate vector field $\bm{u}(\bm{x})$ to induce a change in the spatial domain volume only is isotropic and given by
:::{math}
\bm{u}(\bm{x})=\frac{1}{3}\bm{x}.
:::
The flow map $\bm{\psi}_\epsilon(\bm{x})$ associated with this flow is given by 
:::{math}
\bm{\psi}_\epsilon(\bm{x})=e^{\epsilon/3}\bm{x}
:::
and satisfies the standard ordinary flow map differential equation
:::{math}
\frac{d}{d\epsilon}\bm{\psi}_\epsilon(\bm{x})=\bm{u}(\bm{\psi}_\epsilon(\bm{x})), \qquad \bm{\psi}_0(\bm{x})=\bm{x}.
:::
Under the flow of vector field $\bm{u}$, the volume $V$ of a spatial domain is transformed into the $\epsilon$-dependent volume
:::{math}
V(\epsilon)=e^\epsilon V,
:::
which follows from solving
:::{math}
\frac{dV(\epsilon)}{d\epsilon}=\frac{d}{d\epsilon}\int_{V(\epsilon)}d^3\bm{x}=\int_{V(\epsilon)}\nabla\cdot\bm{u}d^3\bm{x}=\int_{V(\epsilon)}d^3\bm{x}=V(\epsilon),
:::
subject to the initial condition $V(0)=V$. 

Using the Leibniz formula to differentiate "time-dependent" volume integrals, one may then compute
:::{math}
\frac{dZ(T,V(\epsilon))}{d\epsilon}=\frac{1}{N!h^{3N}}\int_{V(\epsilon)^N}\int_{(\mathbb{R}^3)^N}\sum_{i=1}^{N}\nabla_{\bm{x}_i}\cdot\left[\bm{u}(\bm{x}_i) e^{-\frac{H(\bm{\Gamma})}{k_BT}}\right] d\bm{\Gamma}.
:::
Here, the explicit derivative of the integrand with respect to $\epsilon$ vanishes because the Hamiltonian $H$ has no explicit dependence on $\epsilon$, leaving only the divergence term left. Of them, there are a total of $N$ pieces summed together, since the spatial coordinate $\bm{x}_i$ of each atom is integrated over the volume $V(\epsilon)$. The sum of the divergences can is then straightforward to compute using the chainrule andbe computed as is
:::{math}
\begin{aligned}
&\sum_{i=1}^{N}\nabla_{\bm{x}_i}\cdot\left[\bm{u}(\bm{x}_i)\exp\left(-\frac{H(\bm{\Gamma})}{k_BT}\right)\right]\\
&=\sum_{i=1}^{N}\left[\underbrace{\nabla_{\bm{x}_i}\cdot\bm{u}(\bm{x}_i)}_{=1}\exp\left(-\frac{H(\bm{\Gamma})}{k_BT}\right)+\bm{u}(\bm{x}_i)\cdot\nabla_{\bm{x}_i}\exp\left(-\frac{H(\bm{\Gamma})}{k_BT}\right)\right]\\
&=\exp\left(-\frac{H(\bm{\Gamma})}{k_BT}\right)\sum_{i=1}^{N}\left[1-\frac{1}{k_BT}\bm{u}(\bm{x}_i)\cdot\nabla_{\bm{x}_i}H(\bm{\Gamma})\right]\\
&=\exp\left(-\frac{H(\bm{\Gamma})}{k_BT}\right)\left[N+\frac{1}{3k_BT}\sum_{i=1}^{N}\bm{x}_i\cdot\bm{F}_i\right]
\end{aligned}
:::
Substituting this into the $\epsilon$-derivative above one finds
:::{math}
\frac{dZ(T,V(\epsilon))}{d\epsilon}=\frac{1}{N!h^{3N}}\int_{V(\epsilon)^N}\int_{(\mathbb{R}^3)^N}e^{-\frac{H(\bm{\Gamma})}{k_BT}}\left[N+\frac{1}{3k_BT}\sum_{i=1}^{N}\bm{x}_i\cdot\bm{F}_i\right] d\bm{\Gamma}
:::
Evaluating the derivative at $\epsilon=0$ and dividing by the partition function, the result can be expressed in terms of an expectation value with respect to the canonical distribution
:::{math}
\frac{1}{Z}\frac{dZ(T,V(\epsilon))}{d\epsilon}\Big|_{\epsilon=0}=N+\frac{1}{3k_BT}\int_{V^N}\int_{(\mathbb{R}^3)^N}\sum_{i=1}^{N}\bm{x}_i\cdot\bm{F}_i\,P(\bm{\Gamma}) d\bm{\Gamma}
:::


(sec-energy-balance-between-equilibrium-states)=
## <span class="elementary"></span> Energy balance between two equilibrium states and the first law
As the first step to connect the temperature derivatives of specific internal energy and enthalpy to measurable quantities, one investigates the time integral of the total energy balance {numref}`eq-total-energy-balance-material-volume` over a material volume from one spatially homogenous stationary equilibrium state to another. Between the initial and final states, heating or cooling of the volume is allowed. The fluid may also move in complicated patterns inside the volume, but the movement of the volume boundary is controlled by a specifically tailored external force. A relation is then discovered that associates the change in fluid's specific internal energy to the heat applied per unit mass and the changes in the state variables. In this analysis, gravitational acceleration is omitted to allow formation of spatially homogenous equilibrium states. If necessary, experiments could be conducted in space to suppress gravitational effects on equilibrium states. 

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
The differential surface force $\delta\bm{F}_s$ is exerted onto the fluid, and the minus sign in the work rate expression $\dot{W}$ accounts for the work the fluid does against the exerted force. In the absence of gravity, the total energy balance {numref}`eq-total-energy-balance-material-volume`, when integrated over the time interval $t\in[t_0,t_1]$, then provides
:::{math}
:label: eq-first-law-macroscopic
\Delta U=Q-W,
:::
where $\Delta U=U(t_1)-U(t_0)$ is the change in the total internal energy of the material volume. The change in the total kinetic energy $\Delta KE=KE(t_1)-KE(t_0)=0$ vanishes for the fluid is assumed to be at rest both in the initial and final equilibrium states. In literature, the equation {numref}`eq-first-law-macroscopic` is often referred to as the first law of thermodynamics in closed systems, and its interpretations and definitions tend vary to a degree. Here the equation is strictly used to describe energy conservation in the absence of gravitational effects between two homogenous equilibrium states that are stationary.

Consider then two experiments illustrated in {numref}`fig-heating-cylinder`. A fluid is confined in a cylinder with a movable piston. Initially, at time $t_0$, the fluid is at rest and in a thermodynamic equilibrium state with spatially homogenous temperature and pressure. The external force needed to maintain the piston in place corresponds to the equilibrium pressure of the fluid. Heating (or cooling) is then applied at the fluid boundary which causes temperature gradients to develop in the fluid. Through local thermal expansion (or shrinking), density gradients form, the fluid begins to move a little, and small pressure gradients develop. Depending on whether the external force is adjusted over time or not, the piston may stay in place as in {numref}`fig-heating-cylinder-constant-v` or move as in {numref}`fig-heating-cylinder-constant-p`. Once heat is turned off, the fluid begins to settle. Viscous effects and heat conductivity locally turn velocity and temperature gradients into internal energy, until a new spatially homogenous equilibrium state is reached at some later time $t_1$.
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
where the notation $(\cdot)_{v}$ refers to a flow process where the average specific volume over the material volume remains constant (both mass and total volume remain fixed). The result implies that all of the heat applied is converted into fluid's internal energy in a constant volume. If the external force does not match the surface force, the piston experiences a non-zero net force and begins to move. Consequently, the part of the fluid's surface touching the piston moves as well. On the piston surface, the fluid velocity is therefore $\bm{v}|_{A_p}=v_p\bm{\hat{z}}$ where $v_p(t)$ denotes the velocity of the piston with respect to the cylinder axis of orientation. Neither the work rate $\dot{W}(t)$ nor the total work $W$ the fluid does remain zero then. 

To relate the work the fluid does to the external force, one exploits Newton's second law. According to it the piston velocity $v_p$ satisfies the differential equation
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
The change in the fluids internal energy over the material volume then equals 
:::{math}
:label: eq-delta-U-constant-p
(\Delta U)_{p_0}=(Q)_{p_0}-p_0(\Delta V)_{p_0}, 
:::
where the notation $(\cdot)_p$ refers to a process between two equilibrium states against a constant external force that equals the force from fluid's initial and final equilibrium pressure. In such process, the applied heat is divided between a change in the internal energy and volumetric expansion work against constant external pressure.

The initial and final states in the expreriments illustrated in {numref}`fig-heating-cylinder` are spatially homogenous equilibrium states, and the experiments can be carried out for arbitrary amounts of fluid mass. A homogenous macroscopic volume in thermal equilibrium one may describe in terms of intensive quantities as well. Defining heat added per unit mass as $q=Q/m$, the results from the two experiments can therefore be summarized as
:::{math}
:label: eq-delta-u-specific-constant-v-p
\begin{aligned}
(q)_v&=(\Delta u)_v,\\
(q)_p&=(\Delta u)_p+p(\Delta v)_p=(\Delta h)_p.
\end{aligned}
:::
Although the the experiment leading to these results was conducted specifically using a cylinder and a piston, the result applies to arbitrary geometries. The general requirement is that the expansion happens against a constant external pressure, which is required to match the initial and final equilibrium pressure of the fluid.


(sec-cp-cv)=
## <span class="elementary"></span> Specific heats to the rescue
The second step in connecting the missing derivatives of specific internal energy and enthalpy to measurable quantities involves relating the heat applied during a process from one equilibrium state to another to the state variables and the changes in them. This is achieved with quantities referred to as specific heats.

When pure water is gradually heated from one equilibrium state to another at constant volume as in {numref}`fig-heating-cylinder-constant-v`, the temperature is observed to change as in {numref}`fig-heat-delta-T-isochoric`. Starting from the triple line $T=0.01^\circ\text{C}$ at the saturated liquid state ($v=0.001\,\text{m}^3/\text{kg}$), the temperature of the liquid water begins to smoothly increase in reaction to the added heat per unit mass. If the starting point for heating is shifted from the saturated liquid state towards the saturated vapor end of the triple line ($v=206\,\text{m}^3/\text{kg}$), the behaviour differs. The curve behaves first smoothly, then a sharp turn appears, after which the curve behaves smoothly again. The initial state for such curves lies in the liquid-vapor two-phase region, and the change in the curve behaviour corresponds to crossing either the saturated liquid or saturated vapor curve into the single phase region. Similar behaviour is observed for other pure substances as well.

::::{figure} ./figs/fig-heat-delta-T-isochoric.svg
:label: fig-heat-delta-T-isochoric
:align: center
:width: 100%
Water temperature when heated from temperature of $T=0.01^\circ\text{C}$ through subsequent equilibrium states close to each other that all share the same volume.
::::

If pure water is instead heated from one equilibrium state to another against a constant external pressure as in {numref}`fig-heating-cylinder-constant-p`, the temperature response to the applied heat per unit mass differs. As shown in {numref}`fig-heat-delta-T-isobaric`, for pressure values below that of the critical point (approximately $220.6\,\text{bar}$ for pure water), the temperature first increases as heat is added but then suddenly flattens out completely, before continuing to rise smoothly again. For pressure values above that of the critical point, the curve rises constantly instead, with no flat segment. The part of the curve before the flat segment corresponds to temperature rise in the liquid phase, the flat segment to the phase change from saturated liquid to saturated vapor that happens at constant temperature and pressure, and the rising curve after the flat segment to temperature rise in gaseous phase.

::::{figure} ./figs/fig-heat-delta-T-isobaric.svg
:label: fig-heat-delta-T-isobaric
:align: center
:width: 100%
Water temperature when heated from $T=0.01^\circ\text{C}$ through subsequent equilibrium states with constant pressure.
::::

(example-heat-visual-estimation)=
::::{proof:example}
From {numref}`fig-heat-delta-T-isobaric` one may observe that it requires approximately $420\,\text{kJ}$ of heat to increase the temperature of $1\,\text{kg}$ of liquid water from $0^\circ\text{C}$ to $100^\circ\text{C}$ at a pressure of $1\,\text{bar}$. After the temperature of $100^\circ\text{C}$ has been achieved, boiling the $1\,\text{kg}$ of water takes approximately an additional $2260\,\text{kJ}$ of heat. 
::::

The heating-induced temperature rise between two equilibrium states, either at common volume or against a constant external pressure, is characterized by the local slope of the curves in {numref}`fig-heat-delta-T-isochoric` and {numref}`fig-heat-delta-T-isobaric`. However, it is more appealing to consider the heat required per unit mass one needs to increase the temperature of a substance by one Kelvin. Therefore the response to heating is described with the inverse of the local slope, which defines the specific heats
:::{math}
:label: eq-specific-heats-definitions
\begin{aligned}
c_v&=\lim_{(\Delta T)_v\to 0}\frac{(q)_v}{(\Delta T)_v}=\lim_{(\Delta T)_v\to 0}\frac{(\Delta u)_v}{(\Delta T)_v},\\
c_p&=\lim_{(\Delta T)_p\to 0}\frac{(q)_p}{(\Delta T)_p}=\lim_{(\Delta T)_p\to 0}\frac{(\Delta h)_p}{(\Delta T)_p}.
\end{aligned}
:::
Since the slopes of the curves in {numref}`fig-heat-delta-T-isochoric` and {numref}`fig-heat-delta-T-isobaric` are not constant, both $c_v$ and $c_p$ are functions of the fluid's thermodynamic state. The specific heat $c_v$ is defined everywhere, except exactly at the saturation curve where a discontinuity occurs in {numref}`fig-heat-delta-T-isochoric`. The specific heat $c_p$, on the other hand is defined only outside the two-phase region for the inverse slopes of the curves in {numref}`fig-heat-delta-T-isobaric` at the flat region that correspond to phase change are infinite and canot be defined. Instead, the heat required to achive a phase change at constant external pressure is reffered to as latent heat. At the limit where the initial and final equilibrium states of the material volume are infinitesimally close to each other, one finds the missing derivatives of specific internal energy and enthalpy with respect to temperature to correspond to the specific heats
:::{math}
\begin{aligned}
&\lim_{(\Delta T)_v\to 0}\frac{(\Delta u)_v}{(\Delta T)_v}=\left(\frac{\partial u}{\partial T}\right)_v=c_v,\\
&\lim_{(\Delta T)_p\to 0}\frac{(\Delta h)_p}{(\Delta T)_p}=\left(\frac{\partial h}{\partial T}\right)_p=c_p.
\end{aligned}
:::

For water, the dependency of the specific heats $c_v$ and $c_p$ on the thermodynamic state variables are illustrated in {numref}`fig-cv-cp-H2O` in $v$-$T$ diagrams. One recognizes the isocontours of both $c_v$ and $c_p$ to be almost perfectly vertical in a region where temperature is high enough and water vapor is dilute enough (low density, high specific volume). This indicates that the specific heats in the ideal gas region approximately depend on temperature only. For gases, this is a commonly used approximation, and often even a constant value is sufficient over a large temperature range. The accurate values of the specific heats can be computed with both pyromat and coolprop libraries as in the {numref}`example-cv-cp-evaluation`. For evaluating $c_v$, any of the pairs listed in {numref}`tab-pyromat-state-variable-pairs` and {numref}`tab-coolprop-state-variable-pairs` can be used to update the state. For evaluating $c_p$, the pairs valid outside the two-phase region are applicable. The evaluated values can then be used to estimate how much heat is needed to increase the temperature of a substance at constant volume or against a constant external pressure as in {numref}`example-heat-from-cp-cv`.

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

(example-heat-from-cp-cv)=
::::{proof:example}
The heat required to increase the substance temperature at constant volume or at constant pressure in single phase can be computed with the integrals
:::{math}
:enumerated: false
\begin{aligned}
(q)_v&=\int_{T_0}^{T_1}c_vdT,\\
(q)_p&=\int_{T_0}^{T_1}c_pdT.
\end{aligned}
:::
The specific heats $c_v$ and $c_p$ for such calculation are available from pyromat or coolprop, as in {numref}`example-cv-cp-evaluation`, and the integral can be computed numerically using, for example, the trapezoidal rule. The script below provides an example calculation of the heat required to raise temperature of water from close to $0^\circ\text{C}$ until close to $100^\circ\text{C}$ at constant a pressure of $1\,\text{bar}$:

```{literalinclude} python/example-heat-to-increase-temperature.py
:language: python
:start-line: 0
:end-line: 25
:linenos:
```

Running the script prints out $417\,\text{kJ}/\text{kg}$, which is close to the value of $420\,\text{kJ}/\text{kg}$ estimated visually in {numref}`example-heat-visual-estimation`.
::::


(sec-u-h-s)=
## <span class="elementary"></span> Thermodynamic state functions
The fundamental relation stated in {numref}`sec-what-is-missing` enabled finding the expressions {numref}`eq-du-dv-T` and {numref}`eq-dh-dp-T` for the volume and pressure derivatives of the specific internal energy $u$ and enthalpy $h$, respectively. The specific heats introduced in {numref}`sec-cp-cv` provided the missing temperature derivatives of the two state functions at constant volume and pressure, respectively. Together, these pieces of information enable defining the following total differentials for the specific internal energy and enthalpy
:::{math}
:label: eq-du-and-dh
\begin{aligned}
du&=c_vdT+\left[T\left(\frac{\partial p}{\partial T}\right)_v-p\right]dv,\\
dh&=c_pdT+\left[v-T\left(\frac{\partial v}{\partial T}\right)_p\right]dp.
\end{aligned}
:::
The differential for $u$ is defined everywhere except exactly at the saturation curve. In the two-phase region the pressure $p=p_\text{sat}(T)$ and consequently also the derivative $(\partial p/\partial T)_v=dp_\text{sat}(T)/dT$ are independent of the specific volume, though, and only functions of temperature. The differential for $h$, on the other, is only defined outside the two-phase region for both $c_p$ and $(\partial v/\partial T)_p$ are undefined within the two-phase region.

Since the specific internal energy and enthalpy are related through $h=u+pv$, the fundamental relation {numref}`eq-fundamental-relation-du` can be expressed also in terms of the specific enthalpy $h$ by differentiating $dh=du+d(pv)$ and simplifying the result. Together, the two forms for the fundamental relation are given by
:::{math}
:label: eq-fundamental-relation-u-h
\begin{aligned}
du&=Tds-pdv,\\
dh&=Tds+vdp.
\end{aligned}
:::
From the fundamental-relations, the differential for specific entropy can now be written as $ds=(1/T)du+(p/T)dv$ or as $ds=(1/T)dh-(v/T)dp$. Substituing the differentials {numref}`eq-du-and-dh` for specific internal energy and enthalpy, two differential expressions for the specific entropy are found with respect to different state variable pairs
:::{math}
:label: eq-ds
ds=\left\{\begin{aligned}
&\frac{c_v}{T}dT+\left(\frac{\partial p}{\partial T}\right)_v dv,\\
&\frac{c_p}{T}dT-\left(\frac{\partial v}{\partial T}\right)_p dp.
\end{aligned}\right.
:::
The first one, expressed in the state variables $T$ and $v$, is valid everywhere the same way $du$ is. The second one, expressed in terms of $T$ and $p$, is valid only outside the two-phase region, similarly to as $dh$ is. From the total differentials $du$ and $ds$, the changes of the state functions $u$ and $s$ from state $(T_0,v_0)$ to state $(T_1,v_1)$ can be calculated with the line integrals
:::{math}
\begin{aligned}
u(T_1,v_1)=u(T_0,v_0)+\int_Cdu,\\
s(T_1,v_1)=s(T_0,v_0)+\int_Cds,
\end{aligned}
:::
where the curve $C=(T,v) $ is any set of connected points in a $v$-$T$ diagram from the state $(T_0,v_0)$ to the state $(T_1,v_1)$. Once the change in $u$ is computed, the change in specific enthalpy is obtained using $h=u+pv$. Calculation of such integral is illustrated in {numref}`example-delta-u`. 

(example-delta-u)=
::::{proof:example}
Parametrize the curve as $C(\ell)=(T(\ell),v(\ell))$ with respect to $\ell\in[0,1]$. Taking into account that
:::{math}
:enumerated: false
\left(\frac{\partial p}{\partial T}\right)_v=\frac{\beta_p}{\kappa_T},
:::
the line integral for the change in specific internal energy transforms into an ordinary integral over the parameter $\ell$, and the change in the specific internal energy between the states $(T_0,v_0)$ and $(T_1,v_1)$ becomes
:::{math}
:enumerated: false
u(T_1,v_1)=u(T_0,v_0)+\int_0^1\left[c_v\frac{dT}{d\ell}+\left(T\frac{\beta_p}{\kappa_T}-p\right)\frac{dv}{d\ell}\right]d\ell
:::
Pressure $p$, the isochoric specific heat $c_v$, the isobaric thermal expansion coefficient $\beta_p$ and the isothermal compressibility coefficient $\kappa_T$ can all be evaluated as functions of $T(\ell)$ and $v(\ell)$ using the coolprop library. The integral can then be computed using the function quad from scipy.integrate library. The script below showcases the calculation along two different curves $C_a$ and $C_b$ that both start at the state $T_0=500^\circ\text{C}$ and $v_0=0.01\,\text{m}^3/\text{kg}$ and end at the state $T_1=200^\circ\text{C}$ and $v_1=1\,\text{m}^3/\text{kg}$ but otherwise differ.
```{literalinclude} python/example-delta-u.py
:language: python
:start-line: 0
:end-line: 47
:linenos:
```
Running the script returns $u(T_1,v_1)-u(T_0,v_0)=-207.245\,\text{kJ}/\text{kg}$ along both curves. This illustrates that the change in specific internal energy, as well as in specific enthalpy and entropy, is indepedent of how the curve for the integration is chosen.

:::{image} ./figs/example-fig-delta-u-curves.svg
:align: center
:width: 90%
:::

::::

By fixing a reference state $(T_0,v_0)$ and reference values $u_0=u(T_0,v_0)$, $h_0=h(T_0,v_0)$, and $s_0=s(T_0,v_0)$ , the state functions $u$, $h$, and $s$ can be evalated at any other state $(T,v)$ by calculating the associated line integrals. To avoid repetitive manual calculations of the line integrals every time a value of the functions is of interest, both pyromat and coolprop offer methods to evaluate the functions from the specified state variables. With pyromat, one calls the methods e(), h(), and s() as below for carbon dioxide: 
```{literalinclude} python/example-uhs-evaluation.py
:language: python
:start-line: 0
:end-line: 29
:linenos:
```
With Coolprop, one first updates the AbstractState instance and then calls the methods umass(), hmass(), and smass() as below 
```{literalinclude} python/example-uhs-evaluation.py
:language: python
:start-line: 31
:end-line: 49
:linenos:
:lineno-match:
```
Running the code snippets above reveals that pyromat and coolprop return differing values of $u$, $h$, and $s$ for carbon dioxide. This is a consequence of using different reference states. Nevertheless, the snippets reveals that both libraries return the same differences $u_1-u_0$, $h_1-h_0$, and $s_1-s_0$ in the state function values between two states. This is important to keep in mind when using the libraries. Finally, in pyromat, all of the state function methods can be called with input state variable pairs listed in {numref}`tab-pyromat-state-variable-pairs`. The acceptable state variable input pairs to update the substance state with coolprop are listed in {numref}`tab-coolprop-state-variable-pairs`. 


For water, the functions $u$, $h$, and $s$ are illustrated in the $v$-$T$ diagrams in {numref}`fig-vT-u-H2O`, {numref}`fig-vT-h-H2O`, and {numref}`fig-vT-s-H2O`. In the diagrams for $u$ and $h$, one may observe the isocontours of $u$ and $h$ both to be almost vertical and horizontally equidistant at sufficiently large $v$. In such domains, both functions approximately depend on the temperature only, reflecting the behaviour of the specific heats in the same region illustrated in {numref}`fig-cv-H2O` and {numref}`fig-cp-H2O`. This is a common feature in the gaseous phase, that internal energy and enthalpy are approximately functions of temperature only. In the diagram for $s$, no simple vertical or horizontal segments appear. However, in the gaseous region, the isocontours of specific entropy appear to behave in a strikingly uniform manner. This behaviour can be explained by studying the differential {numref}`eq-ds` along the specific entropy iscontours for which $ds=0$. In such case, the specific volume and temperature satisty the differential equation
:::{math}
\frac{d\ln v}{dT}\underset{ds=0}{=}-\frac{c_v}{vT}\left(\frac{\partial T}{\partial p}\right)_v\underset{\text{Ideal gas}}{=}-\frac{c_v}{R_sT}.
:::
As the isochoric specific heat for a gas is approximately a function of temperature only and a rather constant as well, the slope of the specific entropy isocontours in the log-linear scale should be negative and depend approximately only on temperature. And exactly this behaviour is seen in {numref}`fig-vT-s-H2O` in the gas region. 

:::{figure} ./figs/fig-vT-u-H2O.svg
:label: fig-vT-u-H2O
:align: center
:width: 100%
The isocontours of $u$ in a $v$-$T$ diagram for water.
:::

:::{figure} ./figs/fig-vT-h-H2O.svg
:label: fig-vT-h-H2O
:align: center
:width: 100%
The isocontours of $h$ in a $v$-$T$ diagram for water.
:::

:::{figure} ./figs/fig-vT-s-H2O.svg
:label: fig-vT-s-H2O
:align: center
:width: 100%
The isocontours of $s$ in a $v$-$T$ diagram for water.
:::

In engineering applications, the values of the state functions for states close to the saturation curve are often of particular interest, especially so in the analysis of power plants and refrigeration systems. Within the two-phase region, the values of the state functions obey a similar linear relation with respect to the vapor quality $x$ as the specific volume
:::{math}
:label: eq-u-h-s-two-phase
\begin{aligned}
u&=(1-x)u_\text{liq}+x\,u_\text{vap},\\
h&=(1-x)h_\text{liq}+x\,h_\text{vap},\\
s&=(1-x)s_\text{liq}+x\,s_\text{vap}.
\end{aligned}
:::
Here $u_\text{liq}$, $h_\text{liq}$, and $s_\text{liq}$ are the values on the saturated liquid curve at given temperature $T$ while $u_\text{vap}$, $h_\text{vap}$, and $s_\text{vap}$ are the values on the saturated vapor curve at the same temperature. In {numref}`sec-energy-balance-between-equilibrium-states`, the heat added per unit mass to change the fluid state from one equilibrium state to another against constant external pressure was seen to equal the change in the specific enthalpy between the equilibrium states, namely $(q)_p=(\Delta h)_p$. In {numref}`sec-cp-cv` the flat region representing phase change in the corresponding experimental data shown in {numref}`fig-heat-delta-T-isobaric` was referred to as latent heat. The latent heat therefore corresponds to the enthalpy change from the saturated liquid to saturated vapor state
:::{math}
:label: eq-latent-heat
l=h_\text{vap}-h_\text{liq}.
:::
In the analysis of turbines and compressors, the values of specific enthalpy and entropy close to the saturated vapor curve are essential. In the analysis of heat exchangers, the latent heat that requires values of specific enthalpy on both the saturated liquid and vapor curves is often needed. For visual analysis, the isocontours of $h$ and $s$ in the $v$-$T$ diagrams {numref}`fig-vT-h-H2O` and {numref}`fig-vT-s-H2O` are unfortunately quite packed and difficult to read close to the saturation curve, making also the visual estimation of the latent heat impractical. To circumvent this issue, the specific enthalpy and entropy are often used as axis for the diagrams, and isocontours of temperature or pressure are drawn instead. Such $p$-$h$ and $T$-$s$ diagrams for water are shown in {numref}`fig-ph-T-x-H2O` and {numref}`fig-Ts-p-H2O`, respectively. Using the $p$-$h$ diagram, estimation of the latent heat for phase change is illstrated in {numref}`example-latent-heat`.

:::{figure} ./figs/fig-ph-T-x-H2O.svg
:label: fig-ph-T-x-H2O
:align: center
:width: 100%
The $p$-$h$ diagram for water.
:::

:::{figure} ./figs/fig-Ts-p-H2O.svg
:label: fig-Ts-p-H2O
:align: center
:width: 100%
The $T$-$s$ diagram for water.
:::

(example-latent-heat)=
::::{proof:example}
Add here an example of how to calculate the latent heat using both the $p$-$h$ diagram and data libraries.
::::

In the applications one occasionally also needs to capability to use the state functions $u$, $h$, or $s$ as input variables to evaluate state variables. For example, in the analysis of turbines and compressors, one typically has to evaluate temperature enthalpy from pressure and entropy and temperature from pressure and enthalpy. Both pyromat and coolprop support such evaluations to a degree. The acceptable input pairs are listed in {numref}`tab-pyromat-state-function-input-pairs` and {numref}`tab-coolprop-state-function-input-pairs` and their use is illustrated in {numref}`example-state-variables-from-state-functions`.

:::{table} Acceptable pyromat input parameter pairs that include the state functions $u$, $h$, and $s$.
:label: tab-pyromat-state-function-input-pairs
:align: center
:class: booktabs

| Variable pair | Input pair | Single-phase | Two-phase |
|:---|:---|:---:|:---:|
| $(p,\{u,h,s\})$ | p and $\{$e, h, s$\}$ | Yes | Yes |
| $(T,\{u,h,s\})$ | p and $\{$e, h, s$\}$ | Yes | Yes |
| $(d,\{u,h,s\})$ | p and $\{$e, h, s$\}$ | Yes | Yes |
| $(v,\{u,h,s\})$ | p and $\{$e, h, s$\}$ | Yes | Yes |
| $(x,\{u,h,s\})$ | p and $\{$e, h, s$\}$ | No  | Yes |
:::

:::{table} Acceptable coolpropt input parameter pairs that include the state functions $u$, $h$, and $s$.
:label: tab-coolprop-state-function-input-pairs
:align: center
:class: booktabs

| Variable pair | Input Key | Single-phase | Two-phase |
|:---|:---|:---:|:---:|
| $(\rho,u)$ | DmassUmass_INPUTS | Yes | Yes |
| $(\rho,h)$ | DmassHmass_INPUTS | Yes | Yes |
| $(\rho,s)$ | DmassSmass_INPUTS | Yes | Yes |
| $(p,s)$ | PSmass_INPUTS | Yes | Yes |
| $(p,u)$ | PUmass_INPUTS | Yes | Yes |
| $(h,p)$ | HmassP_INPUTS | Yes | Yes |
| $(T,u)$ | TUmass_INPUTS | Yes | Yes |
| $(h,T)$ | HmassT_INPUTS | Yes | Yes |
| $(s,T)$ | SmassT_INPUTS | Yes | Yes |
| $(x,s)$ | QSmass_INPUTS | No | Yes |
| $(h,x)$ | HmassQ_INPUTS | No | Yes |
| $(s,u)$ | SmassUmass_INPUTS | Yes | Yes |
| $(h,s)$ | HmassSmass_INPUTS | Yes | Yes |
:::

(example-state-variables-from-state-functions)=
::::{proof:example}
Add here an example of how one calculates enthalpy from pressure and entropy and temperature from pressure and enthalpy.
::::

(sec-f-g)=
## <span class="intermediate"></span> Thermodynamic potentials and calculation of properties

The specific Helmholtz and Gibbs free energies $f$ and $g$ encountered in {numref}`sec-what-is-missing` are defined
:::{math}
:label: eq-f-g
\begin{aligned}
f&=u-Ts,\\
g&=h-Ts,
\end{aligned}
:::
and were observed to have the total differentials
:::{math}
:label: eq-df-dg
\begin{aligned}
df&=-sdT-pdv,\\
dg&=-sdT+vdp.
\end{aligned}
:::
Once $u$, $h$, and $s$ are available, construction of $f$ and $g$ requires only little additional work. Despite this, the functions provide the basis for modern thermodynamic data libraries such as pyromat and coolprop. The reason is that all other thermodynamic quantities can be computed from $f$ or $g$ via differentiation. 

To see how different quantities are computed from $f$, assume it to be known and a function of $T$ and $v$ as the differential {numref}`eq-df-dg` implies. Since
:::{math}
df=\left(\frac{\partial f}{\partial T}\right)_vdT+\left(\frac{\partial f}{\partial v}\right)_Tdv,
:::
comparison with the differential {numref}`eq-df-dg` implies that the specific entropy and pressure as functions of $T$ and $v$ correspond to the negatives of the temperature and volume derivatives of the Helmholtz function, respectively
:::{math}
:label: eq-s-p-from-f
\begin{aligned}
s&=-\left(\frac{\partial f}{\partial T}\right)_v, &
p&=-\left(\frac{\partial f}{\partial v}\right)_T.
\end{aligned}
:::
The specific internal energy is then obtained by substituting the expression for the specific entropy
:::{math}
:label: eq-u-from-f
u=f+Ts=f-T\left(\frac{\partial f}{\partial T}\right)_v,
:::
and the specific enthalpy is obtained by using the expression for specific internal energy above and substituing the expression for pressure
:::{math}
:label: eq-h-from-f
h=u+pv=f-T\left(\frac{\partial f}{\partial T}\right)_v-v\left(\frac{\partial f}{\partial v}\right)_T.
:::
The isochoric specific heat is the temperature derivative of specific internal energy at constant volume and is straightforward to compute by differentiating {numref}`eq-u-from-f`. The result is
:::{math}
:label: eq-cv-from-f
c_v=\left(\frac{\partial u}{\partial T}\right)_v=-T\left(\frac{\partial^2f}{\partial T^2}\right)_v.
:::
As observed above, the isothermal compressibility coefficient $\kappa_T$ is related to the pressure-derivative of volume at constant pressure which is the inverse of the volume-derivative of pressure at constant temperature. Considering that pressure is the negative volume derivative of $f$, the expression for the isothermal compressibility coefficient becomes
:::{math}
:label: eq-kappa_T-from-f
\kappa_T=-\frac{1}{v}\left(\frac{\partial v}{\partial p}\right)_T=-\frac{1}{v\left(\frac{\partial p}{\partial v}\right)_T}=\frac{1}{v\left(\frac{\partial^2f}{\partial v^2}\right)}.
:::

The pressure $p$, the state functions $u$, $h$, and $s$, the isochoric specific heat $c_v$, and the isothermal compressibility coefficient $\kappa_T$ follow from the Helmholtz function $f$ in a straightforward manner. Calculation of the remaining coefficients, the isobaric specific heat $c_p$ and the isobaric thermal expansion coefficient $\beta_p$, is somewhat more involved. It is beneficial to start by expressing the temperature derivative of specific volume at constant pressure in terms of derivatives of pressure by using the permutation rule {numref}`eq-derivative-permutation` from {numref}`sec-differential-relations`. Assigning $x=v$, $y=T$, and $z=p$, one obtains
:::{math}
:label: eq-dv_dT_p-from-f
\left(\frac{\partial v}{\partial T}\right)_p=-\frac{\left(\frac{\partial p}{\partial T}\right)_v}{\left(\frac{\partial p}{\partial v}\right)_T}.
:::
Substituting the expression for pressure then provide the expression for the isobaric thermal expansion coefficient
:::{math}
:label: eq-beta_p-from-f
\beta_p=\frac{1}{v}\left(\frac{\partial v}{\partial T}\right)_p=-\frac{\frac{\partial^2f}{\partial T\partial v}}{v\left(\frac{\partial^2f}{\partial v^2}\right)_T}.
:::
The calculation of the isobaric specific heat involves a temperature derivative of the specific enthalpy at constant pressure. However, the variables of specific enthalpy $h$ computed from $f$ with {numref}`eq-h-from-f` are $T$ and $v$ and differentiation at constant $p$ cannot be performed directly. To circumvent this difficult, one temporarily interprets the specific volume as a function of temperature and pressure so that $u(T,v)=u(T,v(p,T))$ which, together with the partial derivatives of specific internal energy, leads to the Mayer relation that binds the specific heats and the state variables together
:::{math}
\begin{aligned}
c_p&=\left(\frac{\partial h}{\partial T}\right)_p=\left(\frac{\partial u}{\partial T}\right)_p+p\left(\frac{\partial v}{\partial T}\right)_p\\
&=\left(\frac{\partial u}{\partial T}\right)_v+\left[\left(\frac{\partial u}{\partial v}\right)_T+p\right]\left(\frac{\partial v}{\partial T}\right)_p\\
&=c_v+T\left(\frac{\partial p}{\partial T}\right)_v\left(\frac{\partial v}{\partial T}\right)_p.
\end{aligned}
:::
Substituting the isochoric specific heat given by {numref}`eq-cv-from-f`, the temperature derivative of specific volume at constant pressure given by {numref}`eq-dv_dT_p-from-f`, and pressure given by {numref}`eq-s-p-from-f`, the isobaric specific heat finally becomes
:::{math}
:label: eq-cp-from-f
c_p=-T\left(\frac{\partial^2f}{\partial T^2}\right)_v+T\frac{\left(\frac{\partial^2f}{\partial T\partial v}\right)^2}{\left(\frac{\partial^2f}{\partial v^2}\right)_T}.
:::
The Mayer relation is often written explicitly in terms of the differential response coeffients. Recalling the differential relations between the state variables from {numref}`sec-differential-relations`, the Mayer takes the form commonly found in literature
:::{math}
:label: eq-mayer-relation
c_p-c_v=vT\frac{\beta_p^2}{\kappa_T}
:::

(example-quantities-from-f)=
::::{proof:example}
For a certain substance at a specific volume of $v=0.005\,\text{m}^3/\text{kg}$ and temperature of $T=49^\circ\text{c}$, the specific Helmholtz free energy and its derivatives are listed in the table below:

:::{table} 
:align: center
:class: booktabs
| | $f$ | $\frac{\partial f}{\partial T}$ | $\frac{\partial f}{\partial v}$ | $\frac{\partial^2f}{\partial T^2}$ | $\frac{\partial^2f}{\partial T\partial v}$ | $\frac{\partial^2f}{\partial v^2}$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Unit  | $\frac{\text{kJ}}{\text{kg}}$ | $\frac{\text{kJ}}{\text{kg}\,\text{K}}$ | $\frac{\text{MJ}}{\text{m}^3}$ | $\frac{\text{J}}{\text{kg}\,\text{K}^2}$ | $\frac{\text{kJ}}{\text{m}^3\,\text{K}}$ | $\frac{\text{MJ}\,\text{kg}}{\text{m}^6}$ |
| Value | 204.0 | 0.9513 | -7.568 | -2.779 | -58.80 | 808.1 |
:::
From the values, one may compute pressure with {numref}`eq-s-p-from-f` to obtain
:::{math}
:enumerated: false
p=-\left(\frac{\partial f}{\partial v}\right)_T=75.68\,\text{bar},
:::
the specific internal energy, enthalpy, and entropy with {numref}`eq-u-from-f`, {numref}`eq-h-from-f`, {numref}`eq-s-p-from-f`, respectively, to obtain
:::{math}
:enumerated: false
\begin{aligned}
u&=f-T\left(\frac{\partial f}{\partial T}\right)_v=-102.5\,\text{kJ}/\text{kg},\\
h&=f-T\left(\frac{\partial f}{\partial T}\right)_v-v\left(\frac{\partial f}{\partial v}\right)_T=-64.62\,\text{kJ}/\text{kg},\\
s&=-\left(\frac{\partial f}{\partial T}\right)_v=-0.9513\,\text{kJ}/\text{kg}/\text{K}.
\end{aligned}
:::
With {numref}`eq-cv-from-f` and {numref}`eq-cp-from-f`, the specific heats become
:::{math}
:enumerated: false
\begin{aligned}
c_v&=-T\left(\frac{\partial^2f}{\partial T^2}\right)_v=0.8953\,\text{kJ}/\text{kg}/\text{K},\\
c_p&=-T\left(\frac{\partial^2f}{\partial T^2}\right)_v+T\frac{\left(\frac{\partial^2f}{\partial T\partial v}\right)^2}{\left(\frac{\partial^2f}{\partial v^2}\right)_T}=2.274\,\text{kJ}/\text{kg}/\text{K},
\end{aligned}
:::
and with {numref}`eq-beta_p-from-f` and {numref}`eq-kappa_T-from-f`, the isobaric thermal expansion coefficient and the isothermal compressibility coefficients become
:::{math}
:enumerated: false
\begin{aligned}
\beta_p&=-\frac{\frac{\partial^2f}{\partial T\partial v}}{v\left(\frac{\partial^2f}{\partial\
 v^2}\right)_T}=0.01455\,\text{K}^{-1},\\
 \kappa_T&=\frac{1}{v\left(\frac{\partial^2f}{\partial v^2}\right)_T}=0.02475\,\text{bar}^{-1}.
\end{aligned}
:::
::::

To see how the thermodynamic quantities can be computed equivalently from $g$, assume it to be known and a function of $T$ and $p$ as the differential {numref}`eq-df-dg` implies. Since
:::{math}
dg=\left(\frac{\partial g}{\partial T}\right)_pdT+\left(\frac{\partial g}{\partial p}\right)_Tdp,
:::
comparison with the differential {numref}`eq-df-dg` implies that the specific entropy and specific volume as functions of $T$ and $p$ relate to the derivatives of the Gibbs function
:::{math}
:label: eq-s-v-from-g
s=-\left(\frac{\partial g}{\partial T}\right)_p, \qquad v=\left(\frac{\partial g}{\partial p}\right)_T.
:::
The specific enthalpy is then obtained by substituting the expression for specific entropy
:::{math}
:label: eq-h-from-g
h=g+Ts=g-T\left(\frac{\partial g}{\partial T}\right)_p,
:::
and the specific internal energy is obtained by using the expression for the specific enthalpy above and substituting the expression for specific volume
:::{math}
:label: eq-u-from-g
u=h-pv=g-T\left(\frac{\partial g}{\partial T}\right)_p-p\left(\frac{\partial g}{\partial p}\right)_T
:::
The isobaric specific heat is the temperature derivative of specific enthalpy at constant pressure and is now straightforward to compute by differentiating {numref}`eq-h-from-g`. The result is
:::{math}
:label: eq-cp-from-g
c_p=\left(\frac{\partial h}{\partial T}\right)_p=-T\left(\frac{\partial^2g}{\partial T^2}\right)_p.
:::
Since $v$ is now a function of $T$ and $p$, both the isobaric thermal expansion coefficient and the isothermal compressibility coefficient are straightforward to compute by substituting the expression for specific volume
:::{math}
:label: eq-beta_p-kappa_T-from-g
\begin{aligned}
\beta_p&=\frac{1}{v}\left(\frac{\partial v}{\partial T}\right)_p=\frac{\frac{\partial^2g}{\partial T\partial p}}{\left(\frac{\partial g}{\partial p}\right)_T}\\
\kappa_T&=-\frac{1}{v}\left(\frac{\partial v}{\partial p}\right)_T=-\frac{\left(\frac{\partial^2g}{\partial p^2}\right)_T}{\left(\frac{\partial g}{\partial p}\right)_T}
\end{aligned}
:::
Finally, the isochoric specific heat is found by substituting the expressions {numref}`eq-s-v-from-g` for the specific volume, {numref}`eq-cp-from-g` for the isobaric specific heat, and {numref}`eq-beta_p-kappa_T-from-g` for the differential response coeffients into the Mayer relation {numref}`eq-mayer-relation`, leading to
:::{math}
:label: eq-cv-from-g
c_v=-T\left(\frac{\partial^2g}{\partial T^2}\right)_p+T\frac{\left(\frac{\partial^2g}{\partial T\partial p}\right)^2}{\left(\frac{\partial^2g}{\partial p^2}\right)_T}
:::
The summary of computing of the thermodynamic quantities from either $f$ or $g$ is provided in {numref}`tab-quantities-from-f-g`.

(example-quantities-from-g)=
::::{proof:example}
For a certain substance at a pressure of $p=66\,\text{bar}$ and temperature of $T=47^\circ\text{C}$, the specific Gibbs free energy and its derivatives are listed in the table below:

:::{table} 
:align: center
:class: booktabs
| | $g$ | $\frac{\partial g}{\partial T}$ | $\frac{\partial g}{\partial p}$ | $\frac{\partial^2g}{\partial T^2}$ | $\frac{\partial^2g}{\partial T\partial p}$ | $\frac{\partial^2g}{\partial p^2}$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Unit  | $\frac{\text{kJ}}{\text{kg}}$ | $\frac{\text{kJ}}{\text{kg}\,\text{K}}$ | $\frac{\text{kJ}}{\text{kg}\,\text{bar}}$ | $\frac{\text{J}}{\text{kg}\,\text{K}^2}$ | $\frac{\text{J}}{\text{kg}\,\text{bar}\,\text{K}}$ | $\frac{\text{J}}{\text{kg}\,\text{bar}^2}$ |
| Value | 234.6 | 0.8956 | 0.6195 | -5.779 | 6.923 | -15.44 |
:::
From the values, one may compute the specific volume {numref}`eq-s-v-from-g` to obtain
:::{math}
:enumerated: false
v=\left(\frac{\partial g}{\partial p}\right)_T=0.006195\,\text{m}^3/\text{kg},
:::
the specific internal energy, enthalpy, and entropy with {numref}`eq-u-from-g`, {numref}`eq-h-from-g`, {numref}`eq-s-v-from-g`, respectively, to obtain
:::{math}
:enumerated: false
\begin{aligned}
u&=g-T\left(\frac{\partial g}{\partial T}\right)_p-p\left(\frac{\partial g}{\partial p}\right)_T=-93.01\,\text{kJ}/\text{kg},\\
h&=g-T\left(\frac{\partial g}{\partial T}\right)_p=-52.13\,\text{kJ}/\text{kg},\\
s&=-\left(\frac{\partial g}{\partial T}\right)_p=-0.8956\,\text{kJ}/\text{kg}/\text{K}.
\end{aligned}
:::
With {numref}`eq-cv-from-g` and {numref}`eq-cp-from-g`, the specific heats become
:::{math}
:enumerated: false
\begin{aligned}
c_v&=-T\left(\frac{\partial^2g}{\partial T^2}\right)_p+T\frac{\left(\frac{\partial^2g}{\partial T\partial p}\right)^2}{\left(\frac{\partial^2g}{\partial p^2}\right)_T}=0.8564\,\text{kJ}/\text{kg}/\text{K},\\
c_p&=-T\left(\frac{\partial^2g}{\partial T^2}\right)_p=1.850\,\text{kJ}/\text{kg}/\text{K},
\end{aligned}
:::
and with {numref}`eq-beta_p-kappa_T-from-g`, the isobaric thermal expansion coefficient and the isothermal compressibility coefficients become
:::{math}
:enumerated: false
\begin{aligned}
\beta_p&=\frac{\frac{\partial^2g}{\partial T\partial p}}{\left(\frac{\partial g}{\partial p}\right)_T}=0.01118\,\text{K}^{-1},\\
 \kappa_T&=-\frac{\left(\frac{\partial^2g}{\partial p^2}\right)_T}{\left(\frac{\partial g}{\partial p}\right)_T}=0.02492\,\text{bar}^{-1}.
\end{aligned}
:::
::::

:::{table} Expressions for thermodynamic quantities as computed from the specific Helmholtz and Gibbs specific free energies $f$ and $g$ as functions of $T$ and $v$ or $T$ and $p$, respectively.
:label: tab-quantities-from-f-g
:align: center
:class: booktabs

| Quantity | Expression from $f$| Expression from $g$ |
|:---:|:---:|:---:|
| $v$ | - | $\left(\frac{\partial g}{\partial p}\right)_T$ | 
| $p$ | $-\left(\frac{\partial f}{\partial v}\right)_T$ | - |
| $u$ | $f-T\left(\frac{\partial f}{\partial T}\right)_v$ | $g-T\left(\frac{\partial g}{\partial T}\right)_p-p\left(\frac{\partial g}{\partial p}\right)_T$ | 
| $h$ | $f-T\left(\frac{\partial f}{\partial T}\right)_v-v\left(\frac{\partial f}{\partial v}\right)_T$ | $g-T\left(\frac{\partial g}{\partial T}\right)_p$ | 
| $s$ | $-\left(\frac{\partial f}{\partial T}\right)_v$ | $-\left(\frac{\partial g}{\partial T}\right)_p$ | 
| $c_v$ | $-T\left(\frac{\partial^2f}{\partial T^2}\right)_v$ | $-T\left(\frac{\partial^2g}{\partial T^2}\right)_p+T\frac{\left(\frac{\partial^2g}{\partial T\partial p}\right)^2}{\left(\frac{\partial^2g}{\partial p^2}\right)_T}$ | 
| $c_p$ | $-T\left(\frac{\partial^2f}{\partial T^2}\right)_v+T\frac{\left(\frac{\partial^2f}{\partial T\partial v}\right)^2}{\left(\frac{\partial^2f}{\partial v^2}\right)_T}$ | $-T\left(\frac{\partial^2g}{\partial T^2}\right)_p$ |
| $\beta_p$ | $-\frac{\frac{\partial^2f}{\partial T\partial v}}{v\left(\frac{\partial^2f}{\partial v^2}\right)_T}$ | $\frac{\frac{\partial^2g}{\partial T\partial p}}{\left(\frac{\partial g}{\partial p}\right)_T}$ |
| $\kappa_T$ | $\frac{1}{v\left(\frac{\partial^2f}{\partial v^2}\right)_T}$ | $-\frac{\left(\frac{\partial^2g}{\partial p^2}\right)_T}{\left(\frac{\partial g}{\partial p}\right)_T}$ |
:::

(sec-f-g-in-two-phase-region)=
## <span class="intermediate"></span> Thermodynamic potentials in the liquid-vapor mixture region
The data libraries that evaluate thermodynamic properties by differentiating the thermodynamic potentials use mathematical models that are fitted to experimental data with a large but finite number of parameters. Construction of such fits must be performed with care, particularly in regions where the thermodynamic properties exhibit abrupt changes. 

At a temperature $T$ below the critical temperature $T_\text{crit}$ but above the triple line temperature $T_\text{trp}$, the specific volume within the two-phase region is a linear function of the vapor quality
:::{math}
v(x,T)=(1-x)\,v_\text{liq}(T)+x\,v_\text{vap}(T), \qquad x\in[0,1].
:::
In the same region, pressure is independent of the volume (and of the vapor quality) and a function of temperature alone, corresponding to the saturation pressure
:::{math}
p(x,T)=p_\text{sat}(T), \qquad x\in[0,1].
:::
Along an isothermal curve parametrized by vapor quality
:::{math}
C(x)=(T,v(x,T)),\qquad x\in[0,1],
:::
that passes through the two-phase region from a saturated liquid state to a saturated vapor state at constant temperature $T$, the Helmholtz free energy differential {numref}`eq-df-dg` reduces to
:::{math}
df|_C=(-sdT-pdv)|_C=-p_\text{sat}\left(\frac{\partial v}{\partial x}\right)_Tdx=-p_\text{sat}(v_\text{vap}-v_\text{liq})dx.
:::
This implies that, in the two-phase domain, the Helmholtz function $f$ is linear in the vapor quality and satisfies
:::{math}
f(x,T)=(1-x)\,f_\text{liq}(T)+x\,f_\text{vap}(T), \qquad x\in[0,1],
:::
where the difference in $f$ from saturated liquid $f_\text{liq}$ to the saturated vapor state $f_\text{vap}$ is related to the saturation pressure and the change in the specific volume
:::{math}
:label: eq-f_vap-f_liq
f_\text{vap}-f_\text{liq}=-p_\text{sat}(v_\text{vap}-v_\text{liq}).
:::
Any numerical construction for the function $f$ must strictly obey this observation. 

Furthermore according to the definitions {numref}`eq-f-g`, the difference between $g$ and $f$ satisfies
:::{math}
g-f=h-Ts-(u-Ts)=h-u=pv
:::
In the two phase region, together with {numref}`eq-f_vap-f_liq`, this implies
:::{math}
g_\text{vap}-g_\text{liq}=f_\text{vap}-f_\text{liq}+p_\text{sat}(v_\text{vap}-v_\text{liq})=0
:::
Thus, at a given temperature, the specific Gibbs free energy has the same value for the saturated liquid, the saturated vapor, and every equilibrium mixture of the two phases. The two saturated states therefore correspond to the same point $(T,p_\text{sat}(T))$ in the $p$-$T$ plane. This condition is referred to as the Gibbs phase equilibrium. Since the derivative $(\partial g/\partial p)_T$ equals the specific volume $v$, and the volume experiences a finite change across the two-phase region, the derivative $(\partial g/\partial p)_T$ at the saturation curve $(p,T)=(p_\text{sat}(T),T)$ must be discontinuous. Moreover, the jump in the derivative has to exactly match the difference in specific volume between the saturated liquid and vapor states
:::{math}
\lim_{p\to p\text{sat}(T)^-}\left(\frac{\partial g}{\partial p}\right)_T-\lim_{p\to p_\text{sat}(T)^+}\left(\frac{\partial g}{\partial p}\right)_T=v_\text{vap}(T)-v_\text{liq}(T).
:::
Any numerical construction for the function $g$ must strictly obey this observation.

Finally, assume that a substance is modeled with a given equation of state $p=p_\text{eos}(T,v)$ such as the Van der Waals, the Dieterici, or the Redlich-Kwong equations encountered in {numref}`sec-simple-equations-of-state`.  Along a general isothermal curve
:::{math}
C(v)=(v,T), \qquad v\in[v_0,v_1], 
:::
the change in the corresponding $f_\text{eos}$ becomes
:::{math}
f_\text{eos}(v_1,T)-f_\text{eos}(v_0,T)=\int_Cdf=-\int_{v_0}^{v_1}p_\text{eos}(T,v)dv
:::
If the states $(v_0,T)=(v_\text{liq}(T),T)$ and $(v_1,T)=(v_\text{vap}(T),T)$ are to represent saturated liquid and saturated vapor respectively, then
:::{math}
\int_{v_\text{liq}(T)}^{v_\text{vap}(T)}p_\text{eos}(T,v)dv=f_\text{liq}(T)-f_\text{vap}(T)=p_\text{sat}(T)(v_\text{vap}(T)-v_\text{liq}(T)).
:::
This is precisely the Maxwell equal-area construction {numref}`eq-maxwell-construction` encountered in {numref}`sec-maxwell-construction`: the areas between the pressure curve predicted by the equation of state and the horizontal saturation-pressure line must cancel. 

::::{proof:example}
The diagram below represents a portion of the $f$-$v$ diagram for water. 
:::{image} ./figs/example-fig-fv-T-H2O.svg
:align: center
:width: 100%
:::
Since $f$ is linear in vapor quality and hence in specific volume within the two-phase region, the saturation pressure correponds to the negative of the slope of the temperature isocontours. According to the figure, at $T=300^\circ\text{C}$, the change in $v$ from red saturated liquid curve to the green saturated vapor curve is $\Delta v=20.26\,\ell/\text{kg}$ while the change in $f$ is $\Delta f=-174.0\,\text{kJ}/\text{kg}$. The saturation pressure at the corresponding temperature should then be
:::{math}
:enumerated: false
p_\text{sat}(300^\circ\text{C})=-\frac{\Delta f}{\Delta v}=\frac{174.0\,\text{kJ}/\text{kg}}{20.26\,\ell/\text{kg}}=85.88\,\text{bar}
:::
::::

::::{proof:example}
The diagram below represents a portion of the $g$-$p$ diagram for water. 
:::{image} ./figs/example-fig-gp-T-H2O.svg
:align: center
:width: 100%
:::
Since $(\partial g/\partial p)_T$ is discontinuous on the saturation curve $(p_\text{sat}(T),T)$ the left- and right-side slopes of a temperature isocontour in a $g$-$p$ diagram correspond to the vapor and liquid specific volumes. According to the figure, at $T=350^\circ\text{C}$, the left-side slope suggests a specific vapor volume of
:::{math}
:enumerated: false
v_\text{vap}=\lim_{p\to p_\text{sat}^-}\left(\frac{\partial g}{\partial p}\right)_T=\frac{\Delta g}{\Delta p}=\frac{66\,\text{kJ}/\text{kg}}{75\,\text{bar}}=0.0088\,\text{m}^3/\text{kg}.
:::
The right-side slope suggests a specific liquid volume of 
:::{math}
:enumerated: false
v_\text{liq}=\lim_{p\to p_\text{sat}^+}\left(\frac{\partial g}{\partial p}\right)_T=\frac{\Delta g}{\Delta p}=\frac{21.8\,\text{kJ}/\text{kg}}{125\,\text{bar}}=0.00174\,\text{m}^3/\text{kg}.
:::
Both values are correct for water at $T=350^\circ\text{C}$.
::::

(sec-ideal-gas-state-functions)=
## <span class="elementary"></span> Thermodynamic state functions for the ideal gas model

This section illustrates the practical use of the thermodynamic theory framework by constructing the state functions for the ideal gas model encountered in {numref}`sec-simple-equations-of-state`. Used often in engineering as the first approximation, the ideal gas model and its state functions constitute the backbone for understanding, for example, the modeling and workings of turbines, compressors, and reciprocating engines. As the equation of state for the ideal gas model is a known relation of the state variables, the only missing component is either the isochoric or the isobaric specific heat. Once either one is determined, the state functions follow.

As the first step, recall that the specific internal energy $u$ and enthalpy $h$ away from the two-phase region are smooth functions. Their second derivatives must therefore satisfy $\partial^2u/\partial T\partial v=\partial^2u/\partial v\partial T$ and $\partial^2h/\partial T\partial p=\partial^2h/\partial p\partial T$, respectively. From the differentials {numref}`eq-du-and-dh` for $u$ and $h$, one then finds the thermodynamic compatibility conditions the specific heats must satisfy
:::{math}
:label: eq-cv-cp-compatibility-conditions
\begin{aligned}
\left(\frac{\partial c_v}{\partial v}\right)_T&=T\left(\frac{\partial^2p}{\partial T^2}\right)_v,\\
\left(\frac{\partial c_p}{\partial p}\right)_T&=-T\left(\frac{\partial^2 v}{\partial T^2}\right)_p.
\end{aligned}
:::
For an ideal gas (ig) model, with pressure given by {numref}`eq-ideal-gas-eos`, the compatibility conditions {numref}`eq-cv-cp-compatibility-conditions` imply
:::{math}
\left(\frac{\partial c_v^\text{ig}}{\partial v}\right)_T=0,\qquad \left(\frac{\partial c_p^\text{ig}}{\partial p}\right)_T=0.
:::
The specific heats $c_v^\text{ig}$ and $c_p^\text{ig}$ for an ideal gas are consequently functions of temperature only, and the differentials for $u^\text{ig}$ and $h^\text{ig}$ reduce to
:::{math}
:label: eq-du-and-dh-ideal-gas
du^\text{ig}=c_v^\text{ig}(T)dT, \qquad dh^\text{ig}=c_p^\text{ig}(T)dT.
:::
Furthermore, since enthalpy and internal energy are related through $h=u+pv$, evaluating the difference of the enthalpy and internal energy differentials for an ideal gas results in 
:::{math}
(c_p^\text{ig}(T)-c_v^\text{ig}(T))dT=d(h^\text{ig}-u^\text{ig})=d(pv)=R_sdT,
:::
illustrating that the difference in the ideal gas specific heats is precisely the specific gas constant
:::{math}
:label: eq-mayer-relation-ideal-gas
c_p^\text{ig}-c_v^\text{ig}=R_s.
:::
This result is a special case of the more general Mayer relation {numref}`eq-mayer-relation` encountered in the intermediate {numref}`sec-f-g`. Consequently, it is enough to fit only either $c_v^\text{ig}$ or $c_p^\text{ig}$ to experimental data. Such fits involve polynomial terms, and choosing to fit the isochoric specific heat, one typically sets
:::{math}
\frac{c_v^\text{ig}(T)}{R_s}=\sum_{i=-2}^N a_i T^i,
:::
with $\{a_i\}_{i=-2}^N$ suitable constants that have the appropriate units when temperature is expressed dimensionally. The values of the isochoric specific heats for selected ideal gases are illustrated in {numref}`fig-ideal-gas-cv`. For many gases, it increases with temperature.
:::{figure} ./figs/fig-ideal-gas-cv.svg
:label: fig-ideal-gas-cv
:align: center
:width: 90%
Isochoric specific heats for selected ideal gases.
:::


With $c_v^\text{ig}(T)$ and $c_p^\text{ig}(T)$ available, one may turn the attention to construction of the state functions. Integrating {numref}`eq-du-and-dh-ideal-gas` provides
:::{math}
:label: eq-u-h-ideal-gas
\begin{aligned}
u^\text{ig}(T)&=u_0^\text{ig}+\int_{T_0}^{T}c_v^\text{ig}(T')\,dT',\\
h^\text{ig}(T)&=h_0^\text{ig}+\int_{T_0}^{T}c_p^\text{ig}(T')\,dT',
\end{aligned}
:::
where $u_0^\text{ig}$ is the specific internal energy at the reference temperature $T_0$ and $h_0^\text{ig}=u^\text{ig}_0+R_sT_0$. From {numref}`eq-ds` one finds that the differential for specific entropy simplifies to
:::{math}
ds^\text{ig}=\left\{\begin{aligned}
&\frac{c_v^\text{ig}(T)}{T}dT+R_s\frac{dv}{v},\\
&\frac{c_p^\text{ig}(T)}{T}dT-R_s\frac{dp}{p}\end{aligned}\right.
:::
Integrating from a reference state $(T_0,v_0)$ or $(T_0,p_0=R_sT_0/v_0)$ then gives
:::{math}
:label: eq-s-ideal-gas
s^\text{ig}(T,v)=s_0^\text{ig}+\left\{\begin{aligned}
&\int_{T_0}^{T}\frac{c_v^\text{ig}(T')}{T'}dT'
+R_s\ln\frac{v}{v_0},\\
&\int_{T_0}^T\frac{c_p^\text{ig}(T')}{T'}dT'-R_s\ln\frac{p}{p_0},
\end{aligned}\right.
:::
where $s_0^\text{ig}$ is the specific entropy at the reference state $(T_0,v_0)$. Both expressions are equal, which can be verified by using the relation {numref}`eq-mayer-relation-ideal-gas` for the specific heats and the equation of state {numref}`eq-ideal-gas-eos`.


:::{proof:example}
The pyromat-library implements many of its ideal gas models exactly in this manner. While the multiphase models are available through the class mp.substance, the ideal gas models are available through the class ig.substance. Once it is loaded, methods can be used to evaluate the state functions as below:
```{literalinclude} python/example-pyromat-ig.py
:language: python
:start-line: 0
:end-line: 26
:linenos:
```
::::

(sec-redlich-kwon-framework)=
## <span class="advanced"></span> Thermodynamic framework for the Redlich-Kwong model
The construction of state functions for an ideal gas model in {numref}`sec-ideal-gas-state-functions` was relatively straightforward. For more complicated models the approach differs, though, and relies on the thermodynamic potentials. This section is devoted to illustrating the potential approach while using the Redlich-Kwong model encountered in {numref}`sec-simple-equations-of-state` as a hands-on example. 

Introduce the dimensionless Helmholtz free energy
:::{math}
\alpha=\frac{f}{R_sT}.
:::
Decompose it into an ideal-gas (ig) contribution
:::{math}
\alpha^\text{ig}(T,v)=\frac{f^\text{ig}(T,v)}{R_sT}=\frac{u^\text{ig}(T)-Ts^\text{ig}(T,v)}{R_sT},
:::
and a residual (res) contribution
:::{math}
\alpha^\text{res}(T,v)=\alpha(T,v)-\alpha^\text{ig}(T,v),
:::
which describes the deviation of the dimensionless Helmholtz free energy from its ideal-gas behaviour. At the limit $v\to\infty$, substance behaviour approaches that of an ideal gas, and its dimensionless Helmholtz free energy can be expected to approach the respective ideal gas expression. Hence, the residual contribution is generally required to satisfy
:::{math}
:label: eq-alpha-res-asymptotic
\lim_{v\to\infty}\alpha^\text{res}(T,v)=0.
:::
In {numref}`sec-f-g` all thermodynamic properties were shown to be computable from $f$. Analogously, all residual properties can be computed from $\alpha^\text{res}$. For example, the residual pressure $p^\text{res}=p-p^\text{ig}$ and the residual isochoric specific heat $c_v^\text{res}=c_v-c_v^\text{ig}$, with respect to the their correspoding ideal-gas values $p^\text{ig}$ and $c_v^\text{ig}$, become
:::{math}
:label: eq-p-cv-res-from-alpha-res
\begin{aligned}
p^\text{res}&=-R_sT\left(\frac{\partial\alpha^\text{res}}{\partial v}\right)_T,\\
c_v^\text{res}&=-R_s\left[2T\left(\frac{\partial\alpha^\text{res}}{\partial T}\right)_v+T^2\left(\frac{\partial^2\alpha^\text{res}}{\partial T^2}\right)_v\right]. 
\end{aligned}
:::

A common approach in thermodynamic data libraries is to represent the residual contribution to the dimensionless Helmholtz function by a parametric model $\alpha^\text{res}_\text{model}(T,v,\bm{\theta})$, where $\bm{\theta}=\{\theta_i\}_{i=0}^N$ denotes a set of adjustable parameters. The corresponding thermodynamic properties, such as $p^\text{res}_\text{model}(T,v,\bm{\theta})$ and $c_{v,\text{model}}^\text{res}(T,v,\bm{\theta})$, are then computed from derivatives of this approximation. Experimental measurements are expressed in terms of their residual contributions by subtracting the corresponding ideal-gas values. For example,
:::{math}
\begin{aligned}
p_j^\text{res}&=p_j^\text{exp}-\frac{R_sT_j}{v_j}, \quad j\in\{0,\dots,J\}\\
c_{v,i}^\text{res}&=c_{v,i}^\text{exp}-c_v^\text{ig}(T_i),\quad i\in\{0,\dots,I\},
\end{aligned}
::: 
where the superscript $\text{exp}$ denotes experimental values. A weighted least-squares objective can then be constructed to quantify the deviation between the experimental residual properties and those predicted by the model:
:::{math}
\begin{aligned}
\chi(\bm{\theta})&=\sum_{i=0}^I\left(\frac{c_{v,i}^\text{res}-c_{v,\text{model}}^\text{res}(T_i,v_i,\bm{\theta})}{\Delta c^\text{res}_{v,i}}\right)^2\\
&\quad+\sum_{j=0}^J\left(\frac{p_j^\text{res}-p_\text{model}^\text{res}(T_j,v_j,\bm{\theta})}{\Delta p^\text{res}_j}\right)^2+\cdots,
\end{aligned}
:::
where $\Delta c_{v,i}^\text{res}$ and $\Delta p_j^\text{res}$ represent the uncertainties associated with the residual data, and additional terms can be included for other measured properties. The parameter set $\bm{\theta}$ is then determined by minimizing $\chi(\bm{\theta})$. When the ideal-gas reference properties are themselves obtained through experimental fits, their uncertainties should also be accounted for in the residual data. Both CoolProp and PYroMat employ Helmholtz-energy formulations for their multiphase models, with ideal-gas and residual contributions. The fitting procedure illustrated above is one possible approach to constructing such models.

For models with given equations of state, the fitting phase can often be avoided. Integrating the residual pressure {numref}`eq-p-cv-res-from-alpha-res` with respect to specific volume, the asymptotic condition {numref}`eq-alpha-res-asymptotic` implies that
:::{math}
:label: eq-alpha-residual
\alpha^\text{res}(T,v)=\int_v^\infty\frac{p^\text{res}(T,v')}{R_sT}dv'.
:::
For the Redlich-Kwong pressure $p^\text{rk}$ given by {numref}`eq-redlich-kwong-eos`, the residual pressure with respect to the ideal-gas model becomes
:::{math}
\begin{aligned}
p^\text{res}(T,v)&=p^\text{rk}(T,v)-p^\text{ig}(T,v)\\
&=\frac{R_sTb_s}{v(v-b_s)}-\frac{a_s}{\sqrt{T}v(v+b_s)},
\end{aligned}
:::
and the integral {numref}`eq-alpha-residual` can be evaluated analytically
:::{math}
\alpha^\text{res}(T,v)=\ln\left(\frac{v}{v-b_s}\right)-\frac{a_s}{R_sb_sT^{3/2}}\ln\left(1+\frac{b_s}{v}\right).
:::
With an expression for $\alpha^\text{res}$ available, the Redlich-Kwong state functions can then be evaluated from the specific Helmholtz function
:::{math}
f(T,v)=f^\text{ig}(T,v)+R_sT\alpha^\text{res}(T,v).
::: 
Using the formulae in {numref}`tab-quantities-from-f-g`, one finds
:::{math}
\begin{aligned}
s^\text{rk}&=s^\text{ig}+R_s\ln\left(1-\frac{b_s}{v}\right)-\frac{a_s}{2b_sT^{3/2}}\ln\left(1+\frac{b_s}{v}\right),\\
u^\text{rk}&=u^\text{ig}-\frac{3}{2}\frac{a_s}{b_s\sqrt{T}}\ln\left(1+\frac{b_s}{v}\right),\\
h^\text{rk}&=h^\text{ig}-\frac{3}{2}\frac{a_s}{b_s\sqrt{T}}\ln\left(1+\frac{b_s}{v}\right)+\frac{R_sTb_s}{v-b_s}-\frac{a_s}{\sqrt{T}(v+b_s)}.
\end{aligned}
:::
The residual contributions are observed to vanish at the limit $v\to\infty$, meaning the Redlich-Kwong state functions reduce to their ideal-gas counterparts at the limit. For the specific heats one finds
:::{math}
\begin{aligned}
c_v^\text{rk}&=c_v^\text{ig}+\frac{3}{4}\frac{a_s}{b_sT^{3/2}}\ln\left(1+\frac{b_s}{v}\right)\\
c_p^\text{rk}&=c_v^\text{rk}+vT\frac{(\beta_p^\text{rk})^2}{\kappa_T^\text{rk}},
\end{aligned}
:::
where the isobaric thermal expansion coefficient $\beta_p^\text{rk}$ and the isothermal compressibility coefficient $\kappa_T^\text{rk}$ are computable from the Redlich-Kwong pressure
:::{math}
\begin{aligned}
\beta_p^\text{rk}&=-\frac{1}{v}\frac{\left(\frac{\partial p^\text{rk}}{\partial T}\right)_v}{\left(\frac{\partial p^\text{rk}}{\partial v}\right)_T}\\
\kappa_T^\text{rk}&=-\frac{1}{v\left(\frac{\partial p^\text{rk}}{\partial v}\right)_T}
\end{aligned}
:::

The Redlich-Kwong model described above is implemented as downloadable python class [redlichkwong.py](https://github.com/eerohirvijoki/termis/blob/main/python/redlichkwong.py). The implementation includes also the handling of the two-phase region as estimated by the Maxwell construction that is described {numref}`sec-maxwell-construction`, enabling calculation of the saturation properties. Using the class, it is straightforward to estimate substance properties by specifying only the specific gas constant, the critical point pressure and temperature, and the coefficients for the ideal gas isochoric specific heat fit. The calculation of properties with the class is illustrated in {numref}`example-redlich-kwong-properties` while the visualization of the saturation curve is illustrated in {numref}`example-redlich-kwong-saturation-curve`. 
(example-redlich-kwong-properties)=
::::{proof:example}
The following script illustrates the use of the Redlich-Kwong python class to estimate specific entropy and enthalpy values and changes in them for Carbon dioxide and compares the results with pyromat. The NASA-9 coefficients are used for the Redlich-Kwong model to construct the ideal gas isochoric specific heat.
```{literalinclude} python/example-redlich-kwong-properties.py
:language: python
:start-line: 0
:end-line: 67
:linenos:
```
Running the script reveals that the values for specific entropy and enthalpy differ between the redlich-kwong and pyromat models, but the changes in the quantities are relatively close to each other, indicating completely different choices for the reference poitns. The further the two state points are chosen from the two-phase region, the smaller the differences in the entropy and enthalpy changes between the models become.
::::

(example-redlich-kwong-saturation-curve)=
::::{proof:example}
The following script illustrates the use of the Redlich-Kwong python class by estimating the saturation curve  in a $v$-$T$ diagram for carbon dioxide and compares the result to pyromat data
```{literalinclude} python/example-redlich-kwong-saturation-curve.py
:language: python
:start-line: 0
:end-line: 71
:linenos:
```
:::{image} ./figs/example-fig-redlich-kwong-saturation-curve.svg
:width: 90%
:::

::::


(sec-temperature-equation)=
## <span class="elementary"></span> Fluid temperature equation
Provided that $(\partial u/\partial T)_\rho=c_v>0$ throughout the fluid region, apart from the saturation curve, the internal energy is monotonically increasing with temperature at fixed density and can be inverted to obtain temperature. At the saturation curve, the inversion is understood across the corresponding equilibrium branches. Consequently, both temperature $T(u,\rho)$ and pressure $p=p(\rho,T(u,\rho))$, that are needed to evaluate the stress $\bm{\sigma}$ and heat flux $\bm{q}$ in the fluid equations, can now be computed as functions of density and specific internal energy. This implies that the fluid equations {numref}`eq-fluid-equations` describing the evolution of the fields $(\rho, \bm{v}, u)$ now form a well-defined, closed set of partial differential equations, and no longer contain more fields than there are equations for. Inverting the relation $u(T,\rho)$, however, is not the only way to achieve a closure of the fluid equations. The partial differential equation for the specific internal energy can be directly substituted with a partial differential equation for temperature, avoiding the use of internal energy alltogether.

To see this, use $v=1/\rho$ and consequently $dv=-\rho^{-2}d\rho$ to express the differential {numref}`eq-du-and-dh` for the specific internal energy in the form
:::{math}
du=c_vdT+\left[p-T\left(\frac{\partial p}{\partial T}\right)_\rho\right]\frac{1}{\rho^2}d\rho.
:::
Consequently, the derivatives of $u$ with respect to $T$ and $\rho$ are
:::{math}
\left(\frac{\partial u}{\partial T}\right)_\rho=c_v,\qquad \left(\frac{\partial u}{\partial \rho}\right)_T=\left[p-T\left(\frac{\partial p}{\partial T}\right)_\rho\right]\frac{1}{\rho^2}.
:::
Using the chain rule of differentiation, the material derivative of the specific internal energy field $u(\bm{x},t)=u(T(\bm{x},t),\rho(\bm{x},t))$ becomes
:::{math}
\begin{aligned}
\frac{Du}{Dt}&=\left(\frac{\partial u}{\partial T}\right)_\rho\frac{DT}{Dt}+\left(\frac{\partial u}{\partial \rho}\right)_T\frac{D\rho}{Dt}\\
&=c_v\frac{DT}{Dt}+\left[p-T\left(\frac{\partial p}{\partial T}\right)_\rho\right]\frac{1}{\rho^2}\frac{D\rho}{Dt}
\end{aligned}
:::
Multiplying with $\rho$, substituting the fluid equations for specific internal energy and density {numref}`eq-fluid-equations`, and rearranging for $DT/Dt$, a local partial differential equation for temperature is obtained
:::{math}
:label: eq-fluid-T
\rho c_v\frac{DT}{Dt}=-\nabla\cdot\bm{q}+q_V+\bm{\sigma}:\nabla\bm{v}-\left[T\left(\frac{\partial p}{\partial T}\right)_\rho-p\right]\nabla\cdot\bm{v}.
:::
According to the constitutive relation {numref}`eq-constitutive-relations` and the tensor calculus rules, the double contraction of the stress tensor with the velocity gradient tensor becomes
:::{math}
\bm{\sigma}:\nabla\bm{v}=-p\nabla\cdot\bm{v}+\bm{\tau}:\nabla\bm{v}.
:::
With the viscous contribution to the stress $\bm{\tau}=2\mu\bm{D}+\zeta(\nabla\cdot\bm{v})\bm{I}$, and the expression {numref}`eq-D-tensor` for the traceless tensor $\bm{D}$, the double dot product of the viscous stress and velocity gradient becomes
:::{math}
:label: eq-viscous-heating-term
\bm{\tau}:\nabla\bm{v}=2\mu\bm{D}:\bm{D}+\zeta(\nabla\cdot\bm{v})^2 \geq 0,
:::
which is always non-negative for both the shear and bulk viscosity coefficients $\mu\geq 0$ and $\zeta\geq 0$ are non-negative, and the double contraction of any rank-2 tensor with itself is always non-negative $\bm{D}:\bm{D}=\sum_{i,j=1}^3D_{ij}^2\geq 0$. Considering also the constitutive relation for heat flux $\bm{q}=-\lambda\nabla T$ and that outside the two-phase region $(\partial p/\partial T)_v=\beta_p/\kappa_T$ is related to thermal expansion and compression, the fluid temperature equation finally takes the form
:::{math}
:label: eq-fluid-T-equation
\underbrace{\rho c_v\frac{DT}{Dt}}_{\substack{\text{Change in}\\\text{temperature}\\\text{along the}\\\text{fluid flow}}}=\underbrace{\nabla\cdot(\lambda\nabla T)}_{\substack{\text{Temperature}\\\text{diffusion due}\\\text{to thermal}\\\text{conduction}}}+\underbrace{q_V}_{\substack{\text{Local}\\\text{heat}\\\text{source}}}+\underbrace{\bm{\tau}:\nabla\bm{v}}_{\substack{\text{Viscous}\\\text{heating,}\\\text{always}\,\geq 0}}-\underbrace{T\left(\frac{\partial p}{\partial T}\right)_\rho\nabla\cdot\bm{v}}_{\substack{\text{Thermal}\\\text{expansion and}\\\text{compressibility}\\\text{driven change}}}
:::

In literature, one typically sees various versions of the temperature equation. Often the divergence of the velocity field is assumed negligible, and viscous heating effects are ignored. Under right circumstances, these approximations are defensible modeling choices that enable analytic calculations and solutions. More often than not one finds a temperature equation where the isochoric specific heat is replaced with the isobaric specific heat. Strictly speaking, this is defensible only if the two coeffients are very close to each other in numerical value but a mistake otherwise that appears to carry a historic burden. 

::::{proof:example}
Add here an example of calculating the stationary temperature field in a fluid bearing due to viscous heating.
::::

## <span class="elementary"></span> Fluid entropy equation and the second law of thermodynamics
Changes in the specific internal energy and the state variables are bound to changes in the specific entropy through the fundamental relation {numref}`eq-fundamental-relation-du`. This implies that temperature $T(s,\rho)$ and pressure $p(\rho,T(s,\rho))$ needed to evaluate the stress $\bm{\sigma}$ and heat flux $\bm{q}$ could be interpreted as functions of entropy and density. Consequently, the fluid equations can be closed also by finding a partial differential equation for the specific entropy field $s(\bm{x},t)$. More importantly though, once the equation is found, integrating it over a material volume $V(t)$ leads to the second law of thermodynamics that will play an essential role in engineering analysis of turbines, compressors, pumps and other flow devices that contribute to power plants and refrigerators.

To find the equation for entropy, use $v=1/\rho$ and consequently $dv=-\rho^{-2}d\rho$ to express the fundamental relation {numref}`eq-fundamental-relation-du` in the form
:::{math}
du=Tds+\frac{p}{\rho^2}d\rho.
:::
This implies that the specific internal energy, temperature, and pressure can indeed be interpreted as functions $u=u(s,\rho)$, $T=T(s,\rho)$, and $p=p(s,\rho)$ of specific entropy and density. Further, the implied partial derivatives of $u$ with respect to $s$ and $\rho$ are
:::{math}
\left(\frac{\partial u}{\partial s}\right)_\rho=T,\qquad \left(\frac{\partial u}{\partial \rho}\right)_s=\frac{p}{\rho^2}.
:::
Using the chain rule of differentiation, the material derivative of the specific internal enegy field $u(\bm{x},t)=u(s(\bm{x},t),\rho(\bm{x},t))$ becomes
:::{math}
\begin{aligned}
\frac{Du}{Dt}&=\left(\frac{\partial u}{\partial s}\right)_\rho\frac{Ds}{Dt}+\left(\frac{\partial u}{\partial \rho}\right)_s\frac{D\rho}{Dt}\\
&=T\frac{Ds}{Dt}+\frac{p}{\rho^2}\frac{D\rho}{Dt}
\end{aligned}
:::
Multiplying with $\rho$, substituting the fluid equations {numref}`eq-fluid-equations` for specific internal energy and density, and rearranging for $Ds/Dt$, leads to a local partial differential equation for the specific entropy field
:::{math}
\rho\frac{Ds}{Dt}=\frac{-\nabla\cdot\bm{q}+q_V+\bm{\tau}:\nabla\bm{v}}{T}.
:::
Similar terms are observed as in the fluid's temperature equation {numref}`eq-fluid-T-equation`. Viscous heating $\bm{\tau}:\nabla\bm{v}$, divergence of the heat flux $\nabla\cdot\bm{q}$, and local volumetric heat sources $q_V$ contribute to the local time rate of change of specific entropy along the fluid flow. 

To interpret the partial differential equation for the specific entropy from the perspective of a material volume, it is useful to rewrite the heat flux contribution as a divergence term. Using the calculus rules {numref}`eq-divergence-rules`, one obtains
:::{math}
\frac{-\nabla\cdot\bm{q}}{T}=\nabla\cdot\left(\frac{-\bm{q}}{T}\right)+\frac{\lambda|\nabla T|^2}{T^2}.
:::
Consequently, the local partial differential equation for specific entropy is rewritten as
:::{math}
\rho\frac{Ds}{Dt}=\nabla\cdot\left(\frac{-\bm{q}}{T}\right)+\frac{q_V}{T}+\frac{\lambda|\nabla T|^2}{T^2}+\frac{\bm{\tau}:\nabla\bm{v}}{T}.
:::
Using the identity {numref}`eq-rho-identity` with $\bm{f}=s$, integrating the above equation for specific entropy over a material volume $V(t)$, and converting the volume integral of the divergence term into a surface integral, one finds that the time derivative of entropy contained within a material volume becomes
:::{math}
\begin{aligned}
\underbrace{\frac{d}{dt}\int_{V(t)}\rho sdV}_{\substack{\text{Time rate of change}\\\text{of total entropy within}\\\text{the material volume}\,V(t)}}&=\underbrace{\int_{\partial V(t)}\frac{-\bm{q}\cdot\bm{\hat{n}}}{T}dA}_{\substack{\text{Contribution from heat}\\\text{received or yielded through}\\\text{the volume boundary at the}\\\text{local boundary temperature}}}+\underbrace{\int_{V(t)}\frac{q_V}{T}dV}_{\substack{\text{Contribution from}\\\text{heat received}\\\text{or yielded}\\\text{volumetrically}\\\text{at the local}\\\text{temperature}}}\\
&\quad + \underbrace{\int_{V(t)}\left(\frac{\lambda|\nabla T|^2}{T^2}+\frac{\bm{\tau}:\nabla\bm{v}}{T}\right)dV}_{\substack{\text{Contributions from temperature}\\\text{and velocity field non-uniformities.}\\\text{Both terms always non-negative}\,\geq 0}}
\end{aligned}
:::
From the expression above, one observes that the entropy contained within a material volume may increase or decrease due to heat transfer either caused by heat flux ($\bm{q}\cdot\bm{\hat{n}}|_{\partial V}$) into or out from the volume or by local volumetric absorption or yielding of heat ($q_V$). However, with the heat conducticity and the viscous coefficients non-negative, spatially varying temperature $(\nabla T\neq\bm{0}$) and deformation inducing velocity fields ($\bm{D}\neq \bm{0}$ and $\nabla\bm{v}\neq \bm{0}$) within the material volume can never contribute to decreasing the entropy. If there is no heat transfer into the volume at all ($\bm{q}\cdot\bm{\hat{n}}|_{\partial V}=0$ and $q_V=0$), the entropy of a material volume keeps increasing until the temperature and velocity fields potentially become spatially homogenous and the volume achieves an equilibrium state. 

This observation is known as the second law of thermodynamics. In engineering devices such as turbines, compressors and pumps, heat transfer through the device casing can often be assumed small. In such cases, the entropy of a material volume passing through the device can in practice never decrease. This condition restricts the state change of the fluid through the device and sets an upper limit for the achievable power from turbines and a minimum required power for a compressor or a pump to operate under hypthetical ideal conditions. This information is critical for power plant and refrigeration design and its implications will be discussed further when addressing the applications.

## Summary
Write here the chapter summary.

