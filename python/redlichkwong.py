"""Redlich--Kwong equation of state with a Maxwell construction.

All public inputs and outputs use SI units:
    p : Pa
    T : K
    v : m^3/kg
    u, h, f : J/kg
    s : J/(kg K)
    cv, cp : J/(kg K)
    beta_p : 1/K
    kappa_T : 1/Pa

The ideal-gas isochoric specific heat is represented as

    cv_ig(T) / R_s = sum(a_i * T**i, i=-2,...,N).

Pass ``cv_coeffs`` as a sequence ordered as
    [a_-2, a_-1, a_0, ..., a_N].

The reference values ``u_ref`` and ``s_ref`` define the ideal-gas
contributions at (T_ref, v_ref). By default T_ref=Tc, v_ref=vc, and both
reference values are zero. Additive reference choices do not affect
pressure, specific heats, or response coefficients.

The two-phase region is treated using the Maxwell construction. Equilibrium
state functions are interpolated between saturated liquid and vapor values.
In the two-phase region cp, beta_p, and kappa_T are singular; this class
returns +infinity for those response properties. cv is evaluated from the
derivative of the equilibrium mixture internal energy at fixed specific
volume.
"""

import numpy as np
from scipy.optimize import brentq


class RedlichKwong:
    """Redlich--Kwong real-fluid model in mass-specific SI units."""

    _SQRT2_CUBE_ROOT = 2.0 ** (1.0 / 3.0)
    _BETA = _SQRT2_CUBE_ROOT - 1.0
    _A_RED = 1.0 / _BETA

    def __init__(
        self,
        R_s,
        T_c,
        p_c,
        cv_coeffs,
        M=None,
        T_ref=None,
        v_ref=None,
        u_ref=0.0,
        s_ref=0.0,
        Tr_min=0.20,
        eps=1.0e-14,
    ):
        """Initialize the model.

        Parameters
        ----------
        R_s : float
            Specific gas constant [J/(kg K)].
        T_c : float
            Critical temperature [K].
        p_c : float
            Critical pressure [Pa].
        cv_coeffs : sequence of float
            Coefficients [a_-2, a_-1, a_0, ..., a_N] in
            cv_ig/R_s = sum(a_i*T**i).
        M : float, optional
            Molar mass [kg/mol]. It is stored for convenience but is not
            needed by the mass-specific equation of state.
        T_ref, v_ref : float, optional
            Reference temperature [K] and specific volume [m^3/kg] for the
            ideal-gas contributions. Defaults are Tc and vc.
        u_ref : float
            Ideal-gas internal energy at T_ref [J/kg].
        s_ref : float
            Ideal-gas entropy at (T_ref, v_ref) [J/(kg K)].
        Tr_min : float
            Lower reduced-temperature limit for the Maxwell construction.
            The default 0.20 is a practical lower limit for the numerical Maxwell
            construction; lower temperatures have extremely small saturation
            pressures and increasingly ill-conditioned vapor-volume roots.
        eps : float
            Relative pressure offset from the spinodal pressures when
            bracketing the Maxwell root.
        """
        self.R_s = float(R_s)
        self.Tc = float(T_c)
        self.pc = float(p_c)
        self.M = None if M is None else float(M)

        if self.R_s <= 0.0 or self.Tc <= 0.0 or self.pc <= 0.0:
            raise ValueError("R_s, T_c, and p_c must all be positive")
        if self.M is not None and self.M <= 0.0:
            raise ValueError("M must be positive when supplied")

        coeffs = np.asarray(cv_coeffs, dtype=float)
        if coeffs.ndim != 1 or coeffs.size == 0:
            raise ValueError("cv_coeffs must be a non-empty one-dimensional sequence")
        if not np.all(np.isfinite(coeffs)):
            raise ValueError("cv_coeffs must contain only finite numbers")
        self.cv_coeffs = coeffs.copy()
        self._cv_powers = np.arange(-2, -2 + coeffs.size, dtype=int)

        # Redlich--Kwong parameters obtained from the specified critical point.
        beta = self._BETA
        self.a = self.R_s**2 * self.Tc**2.5 / (9.0 * beta * self.pc)
        self.b = beta * self.R_s * self.Tc / (3.0 * self.pc)
        self.vc = self.R_s * self.Tc / (3.0 * self.pc)

        # Molar gas constant is only available when M has been supplied.
        self.R = None if self.M is None else self.R_s * self.M

        self.eps = float(eps)
        self.Tr_min = float(Tr_min)
        if not (0.0 < self.Tr_min < 1.0):
            raise ValueError("Tr_min must lie strictly between zero and one")
        if self.eps <= 0.0:
            raise ValueError("eps must be positive")

        self.T_ref = self.Tc if T_ref is None else float(T_ref)
        self.v_ref = self.vc if v_ref is None else float(v_ref)
        self.u_ref = float(u_ref)
        self.s_ref = float(s_ref)
        if self.T_ref <= 0.0 or self.v_ref <= self.b:
            raise ValueError("T_ref must be positive and v_ref must exceed b")

        # A lower pressure limit is used by the pressure-based saturation
        # inversion, just as in the VanDerWaals implementation.
        self.pr_min, _, _ = self._prsat_vrliq_vrvap(self.Tr_min)

    # ------------------------------------------------------------------
    # Critical point and dimensional/reduced-coordinate conversions
    # ------------------------------------------------------------------
    def critical_pvT(self):
        """Return (p_c, v_c, T_c) in SI units."""
        return self.pc, self.vc, self.Tc

    def _pr_from_p(self, p):
        return p / self.pc

    def _p_from_pr(self, pr):
        return self.pc * pr

    def _Tr_from_T(self, T):
        return T / self.Tc

    def _T_from_Tr(self, Tr):
        return self.Tc * Tr

    def _vr_from_v(self, v):
        return v / self.vc

    def _v_from_vr(self, vr):
        return self.vc * vr

    # ------------------------------------------------------------------
    # Root handling
    # ------------------------------------------------------------------
    @staticmethod
    def _real_roots(coeffs, lower_bound=None):
        """Return sorted, numerically real roots, optionally above a bound."""
        roots = np.roots(coeffs)
        values = []
        for root in roots:
            scale = max(1.0, abs(float(root.real)))
            if abs(float(root.imag)) <= 1.0e-8 * scale:
                value = float(root.real)
                if lower_bound is None or value > lower_bound:
                    values.append(value)
        values.sort()

        # Remove numerical duplicates (important near a spinodal/critical point).
        unique = []
        for value in values:
            if not unique or abs(value - unique[-1]) > 1.0e-9 * max(
                1.0, abs(value), abs(unique[-1])
            ):
                unique.append(value)
        return np.asarray(unique, dtype=float)

    # ------------------------------------------------------------------
    # Redlich--Kwong equation of state in reduced coordinates
    # ------------------------------------------------------------------
    def _pr_from_vr_Tr(self, vr, Tr):
        """Evaluate the homogeneous RK pressure p_r(v_r,T_r)."""
        beta = self._BETA
        if Tr <= 0.0:
            raise ValueError("Temperature must be positive")
        if vr <= beta:
            raise ValueError("Specific volume must exceed the RK covolume b")
        return (
            3.0 * Tr / (vr - beta)
            - self._A_RED / (np.sqrt(Tr) * vr * (vr + beta))
        )

    def _Tr_from_vr_pr(self, vr, pr):
        """Invert the RK equation for T_r at given v_r and p_r.

        With y=sqrt(T_r), the equation is a cubic with exactly one positive
        physical root for v_r>b_r and positive pressure.
        """
        beta = self._BETA
        if vr <= beta:
            raise ValueError("Specific volume must exceed the RK covolume b")
        if pr <= 0.0:
            raise ValueError("Pressure must be positive")
        coeffs = [
            3.0 / (vr - beta),
            0.0,
            -pr,
            -self._A_RED / (vr * (vr + beta)),
        ]
        roots = self._real_roots(coeffs, lower_bound=0.0)
        if roots.size == 0:
            raise ValueError("Could not find a positive temperature root")
        return roots[-1] ** 2

    def _vr_from_pr_Tr(self, pr, Tr):
        """Return all real physical RK volume roots, sorted increasingly."""
        beta = self._BETA
        if pr <= 0.0:
            raise ValueError("Pressure must be positive")
        if Tr <= 0.0:
            raise ValueError("Temperature must be positive")
        coeffs = [
            pr,
            -3.0 * Tr,
            1.0 / (beta * np.sqrt(Tr)) - 3.0 * Tr * beta - pr * beta**2,
            -1.0 / np.sqrt(Tr),
        ]
        return self._real_roots(coeffs, lower_bound=beta)

    def _dpr_dvr_zeros(self, Tr):
        """Find physical spinodal volumes at fixed reduced temperature."""
        beta = self._BETA
        if Tr <= 0.0:
            raise ValueError("Temperature must be positive")
        q = self._A_RED / (3.0 * Tr**1.5)
        coeffs = [
            1.0,
            2.0 * beta - 2.0 * q,
            beta**2 + 3.0 * beta * q,
            0.0,
            -q * beta**3,
        ]
        return self._real_roots(coeffs, lower_bound=beta)

    # ------------------------------------------------------------------
    # Maxwell construction and saturation states
    # ------------------------------------------------------------------
    def _outer_volume_roots(self, pr, Tr, spinodal_volumes=None):
        """Return the liquid-like and vapor-like volume roots in reduced units.

        The outer roots are bracketed on their monotonic branches instead of
        being extracted from a cubic polynomial with ``numpy.roots``. Near a
        spinodal, the cubic has a nearly repeated root and its numerical
        imaginary part can cause a physical root to be discarded. Bracketing
        the two outer branches avoids that failure mode.
        """
        if spinodal_volumes is None:
            spinodal_volumes = self._dpr_dvr_zeros(Tr)
        if len(spinodal_volumes) != 2:
            raise RuntimeError("Could not resolve the two spinodal volumes")

        beta = self._BETA
        vr_min, vr_max = spinodal_volumes
        pr_min = self._pr_from_vr_Tr(vr_min, Tr)
        pr_max = self._pr_from_vr_Tr(vr_max, Tr)

        if pr < pr_min or pr > pr_max:
            raise ValueError("Pressure lies outside the spinodal pressure interval")

        def residual(vr):
            return self._pr_from_vr_Tr(vr, Tr) - pr

        # On the liquid branch p(v_r) decreases from +infinity at beta
        # to the lower spinodal pressure.
        if pr == pr_min:
            vr_liq = vr_min
        else:
            vr_left = np.nextafter(beta, np.inf)
            vr_liq = brentq(
                residual, vr_left, vr_min,
                xtol=5.0e-324, rtol=1.0e-14, maxiter=300
            )

        # On the vapor branch p(v_r) decreases from the upper spinodal
        # pressure to zero as v_r tends to infinity. The initial upper bound
        # follows the ideal-gas asymptote and is enlarged if necessary.
        if pr == pr_max:
            vr_vap = vr_max
        else:
            vr_right = max(2.0 * vr_max, 6.0 * Tr / pr)
            while residual(vr_right) > 0.0:
                vr_right *= 2.0
                if not np.isfinite(vr_right):
                    raise RuntimeError("Could not bracket the vapor volume root")
            vr_vap = brentq(
                residual, vr_max, vr_right,
                xtol=5.0e-324, rtol=1.0e-14, maxiter=300
            )

        return vr_liq, vr_vap

    def _maxwell_condition(self, pr, Tr):
        """Residual of the equal-area Maxwell condition in reduced units."""
        beta = self._BETA
        spinodals = self._dpr_dvr_zeros(Tr)
        vr_liq, vr_vap = self._outer_volume_roots(pr, Tr, spinodals)

        integral = (
            3.0 * Tr * np.log((vr_vap - beta) / (vr_liq - beta))
            - 1.0
            / (beta**2 * np.sqrt(Tr))
            * np.log(
                (vr_vap / vr_liq)
                * ((vr_liq + beta) / (vr_vap + beta))
            )
        )
        return integral - pr * (vr_vap - vr_liq)

    def _prsat_vrliq_vrvap(self, Tr):
        """Saturation pressure and volumes in reduced coordinates at T_r."""
        if Tr >= 1.0:
            raise ValueError("The temperature must be below the critical point")
        if Tr < self.Tr_min:
            raise ValueError("The temperature is too low for the Maxwell model")

        spinodal_volumes = self._dpr_dvr_zeros(Tr)
        if spinodal_volumes.size != 2:
            raise ValueError(
                "Could not resolve two spinodal volumes at this temperature; "
                "the state may be too close to the critical point"
            )

        vr_min, vr_max = spinodal_volumes
        pr_min = self._pr_from_vr_Tr(vr_min, Tr)
        pr_max = self._pr_from_vr_Tr(vr_max, Tr)
        # Use the exact spinodal pressures as bracket endpoints when the
        # lower spinodal pressure is positive. _maxwell_condition handles the
        # coalescing outer root analytically at each endpoint. When the lower
        # spinodal pressure is negative, start at a small positive pressure,
        # since the vapor branch has no finite root at p=0.
        delta_pr = self.eps * max(abs(pr_max), np.finfo(float).tiny)
        pr_lower = pr_min if pr_min > 0.0 else delta_pr
        pr_upper = pr_max
        if not pr_lower < pr_upper:
            raise RuntimeError("Could not bracket the Maxwell saturation pressure")

        pr_sat = brentq(
            self._maxwell_condition,
            pr_lower,
            pr_upper,
            args=(Tr,),
            xtol=5.0e-324,
            rtol=1.0e-12,
            maxiter=300,
        )
        vr_liq, vr_vap = self._outer_volume_roots(
            pr_sat, Tr, spinodal_volumes
        )
        return pr_sat, vr_liq, vr_vap

    def _Trsat_vrliq_vrvap(self, pr):
        """Saturation temperature and volumes in reduced coordinates at p_r."""
        if pr >= 1.0:
            raise ValueError("The pressure must be below the critical point")
        if pr < self.pr_min:
            raise ValueError("The pressure is too low for the Maxwell model")

        def residual(Tr):
            pr_sat, _, _ = self._prsat_vrliq_vrvap(Tr)
            return pr - pr_sat

        # Keep a small distance from the critical point, where the liquid and
        # vapor roots coalesce and the inverse problem becomes ill-conditioned.
        Tr_upper = 1.0 - 1.0e-8
        Tr_sat = brentq(
            residual,
            self.Tr_min,
            Tr_upper,
            xtol=1.0e-12,
            rtol=1.0e-12,
            maxiter=200,
        )
        _, vr_liq, vr_vap = self._prsat_vrliq_vrvap(Tr_sat)
        return Tr_sat, vr_liq, vr_vap

    def _two_phase_data(self, v, T):
        """Return (p_sat, v_liq, v_vap, x) inside the two-phase dome, else None."""
        Tr = self._Tr_from_T(T)
        if Tr >= 1.0:
            return None
        if Tr < self.Tr_min:
            raise ValueError("The temperature is too low for the Maxwell model")
        vr = self._vr_from_v(v)
        pr_sat, vr_liq, vr_vap = self._prsat_vrliq_vrvap(Tr)
        if vr_liq < vr < vr_vap:
            x = (vr - vr_liq) / (vr_vap - vr_liq)
            return (
                self._p_from_pr(pr_sat),
                self._v_from_vr(vr_liq),
                self._v_from_vr(vr_vap),
                x,
            )
        return None

    # ------------------------------------------------------------------
    # Public pressure/temperature/saturation methods (SI units)
    # ------------------------------------------------------------------
    def p_from_vT(self, v, T):
        """Pressure [Pa] from specific volume [m^3/kg] and temperature [K]."""
        self._validate_vT(v, T)
        vr = self._vr_from_v(v)
        Tr = self._Tr_from_T(T)
        pr = self._pr_from_vr_Tr(vr, Tr)
        if Tr < 1.0:
            pr_sat, vr_liq, vr_vap = self._prsat_vrliq_vrvap(Tr)
            if vr_liq < vr < vr_vap:
                pr = pr_sat
        return self._p_from_pr(pr)

    def T_from_vp(self, v, p):
        """Temperature [K] from specific volume [m^3/kg] and pressure [Pa]."""
        if v <= self.b:
            raise ValueError("Specific volume must exceed the RK covolume b")
        if p <= 0.0:
            raise ValueError("Pressure must be positive")
        vr = self._vr_from_v(v)
        pr = self._pr_from_p(p)
        Tr = self._Tr_from_vr_pr(vr, pr)
        if Tr < self.Tr_min:
            raise ValueError("The temperature is too low for the Maxwell model")
        if self.pr_min <= pr < 1.0:
            Tr_sat, vr_liq, vr_vap = self._Trsat_vrliq_vrvap(pr)
            if vr_liq < vr < vr_vap:
                Tr = Tr_sat
        return self._T_from_Tr(Tr)

    def _vr_from_Tr_x(self, Tr, x):
        if not 0.0 <= x <= 1.0:
            raise ValueError("The vapor quality must be within [0,1]")
        _, vr_liq, vr_vap = self._prsat_vrliq_vrvap(Tr)
        return (1.0 - x) * vr_liq + x * vr_vap

    def _vr_from_pr_x(self, pr, x):
        if not 0.0 <= x <= 1.0:
            raise ValueError("The vapor quality must be within [0,1]")
        _, vr_liq, vr_vap = self._Trsat_vrliq_vrvap(pr)
        return (1.0 - x) * vr_liq + x * vr_vap

    def v_from_Tx(self, T, x):
        """Specific volume [m^3/kg] from saturation temperature [K] and quality."""
        Tr = self._Tr_from_T(T)
        return self._v_from_vr(self._vr_from_Tr_x(Tr, x))

    def v_from_px(self, p, x):
        """Specific volume [m^3/kg] from saturation pressure [Pa] and quality."""
        pr = self._pr_from_p(p)
        return self._v_from_vr(self._vr_from_pr_x(pr, x))

    def psat_vliq_vvap(self, T):
        """Return (p_sat, v_liq, v_vap) in SI units at saturation temperature T."""
        Tr = self._Tr_from_T(T)
        pr_sat, vr_liq, vr_vap = self._prsat_vrliq_vrvap(Tr)
        return (
            self._p_from_pr(pr_sat),
            self._v_from_vr(vr_liq),
            self._v_from_vr(vr_vap),
        )

    def Tsat_vliq_vvap(self, p):
        """Return (T_sat, v_liq, v_vap) in SI units at saturation pressure p."""
        pr = self._pr_from_p(p)
        Tr_sat, vr_liq, vr_vap = self._Trsat_vrliq_vrvap(pr)
        return (
            self._T_from_Tr(Tr_sat),
            self._v_from_vr(vr_liq),
            self._v_from_vr(vr_vap),
        )

    # ------------------------------------------------------------------
    # Ideal-gas reference properties
    # ------------------------------------------------------------------
    def cv_ig_from_T(self, T):
        """Ideal-gas isochoric specific heat [J/(kg K)] at temperature T."""
        if T <= 0.0:
            raise ValueError("Temperature must be positive")
        return self.R_s * float(np.sum(self.cv_coeffs * T**self._cv_powers))

    def cp_ig_from_T(self, T):
        """Ideal-gas isobaric specific heat [J/(kg K)] at temperature T."""
        return self.cv_ig_from_T(T) + self.R_s

    def _integral_cv_ig(self, T):
        """Return integral(cv_ig dT) from T_ref to T [J/kg]."""
        if T <= 0.0:
            raise ValueError("Temperature must be positive")
        total = 0.0
        for ai, power in zip(self.cv_coeffs, self._cv_powers):
            if power == -1:
                term = np.log(T / self.T_ref)
            else:
                exponent = power + 1
                term = (T**exponent - self.T_ref**exponent) / exponent
            total += ai * term
        return self.R_s * total

    def _integral_cv_ig_over_T(self, T):
        """Return integral(cv_ig/T dT) from T_ref to T [J/(kg K)]."""
        if T <= 0.0:
            raise ValueError("Temperature must be positive")
        total = 0.0
        for ai, power in zip(self.cv_coeffs, self._cv_powers):
            if power == 0:
                term = np.log(T / self.T_ref)
            else:
                term = (T**power - self.T_ref**power) / power
            total += ai * term
        return self.R_s * total

    def _u_ig_from_T(self, T):
        return self.u_ref + self._integral_cv_ig(T)

    def _s_ig_from_vT(self, v, T):
        return (
            self.s_ref
            + self._integral_cv_ig_over_T(T)
            + self.R_s * np.log(v / self.v_ref)
        )

    # ------------------------------------------------------------------
    # Single-phase residual properties
    # ------------------------------------------------------------------
    def _alpha_res_from_vT(self, v, T):
        """Residual dimensionless Helmholtz energy alpha^res."""
        if v <= self.b:
            raise ValueError("Specific volume must exceed b")
        if T <= 0.0:
            raise ValueError("Temperature must be positive")
        return (
            np.log(v / (v - self.b))
            - self.a / (self.R_s * self.b * T**1.5) * np.log1p(self.b / v)
        )

    def _u_single(self, v, T):
        return self._u_ig_from_T(T) - (
            1.5 * self.a / (self.b * np.sqrt(T)) * np.log1p(self.b / v)
        )

    def _s_single(self, v, T):
        return (
            self._s_ig_from_vT(v, T)
            + self.R_s * np.log1p(-self.b / v)
            - self.a / (2.0 * self.b * T**1.5) * np.log1p(self.b / v)
        )

    def _cv_single(self, v, T):
        return self.cv_ig_from_T(T) + (
            0.75 * self.a / (self.b * T**1.5) * np.log1p(self.b / v)
        )

    def _dp_dT_v(self, v, T):
        return (
            self.R_s / (v - self.b)
            + self.a / (2.0 * T**1.5 * v * (v + self.b))
        )

    def _dp_dv_T(self, v, T):
        return (
            -self.R_s * T / (v - self.b) ** 2
            + self.a
            / np.sqrt(T)
            * (2.0 * v + self.b)
            / (v**2 * (v + self.b) ** 2)
        )

    # ------------------------------------------------------------------
    # Public state functions and response properties (SI units)
    # ------------------------------------------------------------------
    def u_from_vT(self, v, T):
        """Specific internal energy u [J/kg] from (v,T)."""
        self._validate_vT(v, T)
        data = self._two_phase_data(v, T)
        if data is None:
            return self._u_single(v, T)
        _, v_liq, v_vap, x = data
        return (1.0 - x) * self._u_single(v_liq, T) + x * self._u_single(v_vap, T)

    def s_from_vT(self, v, T):
        """Specific entropy s [J/(kg K)] from (v,T)."""
        self._validate_vT(v, T)
        data = self._two_phase_data(v, T)
        if data is None:
            return self._s_single(v, T)
        _, v_liq, v_vap, x = data
        return (1.0 - x) * self._s_single(v_liq, T) + x * self._s_single(v_vap, T)

    def h_from_vT(self, v, T):
        """Specific enthalpy h [J/kg] from (v,T)."""
        return self.u_from_vT(v, T) + self.p_from_vT(v, T) * v

    def f_from_vT(self, v, T):
        """Specific Helmholtz energy f [J/kg] from (v,T)."""
        return self.u_from_vT(v, T) - T * self.s_from_vT(v, T)

    def g_from_vT(self, v, T):
        """Specific Gibbs energy g [J/kg] from (v,T)."""
        return self.h_from_vT(v, T) - T * self.s_from_vT(v, T)

    def cv_from_vT(self, v, T):
        """Isochoric specific heat cv [J/(kg K)] from (v,T).

        In the two-phase region this is the equilibrium derivative
        (du/dT)_v, evaluated analytically using the Clapeyron equation and
        derivatives of the saturated endpoint volumes.
        """
        self._validate_vT(v, T)
        data = self._two_phase_data(v, T)
        if data is None:
            return self._cv_single(v, T)

        p_sat, v_liq, v_vap, x = data
        delta_v = v_vap - v_liq

        # Saturated endpoint properties and their single-phase cv values.
        u_liq = self._u_single(v_liq, T)
        u_vap = self._u_single(v_vap, T)
        s_liq = self._s_single(v_liq, T)
        s_vap = self._s_single(v_vap, T)
        cv_liq = self._cv_single(v_liq, T)
        cv_vap = self._cv_single(v_vap, T)

        # Clapeyron: dp_sat/dT = (s_v-s_l)/(v_v-v_l).
        dp_sat_dT = (s_vap - s_liq) / delta_v

        # Derivatives of saturated specific volumes along the coexistence curve.
        pT_liq = self._dp_dT_v(v_liq, T)
        pT_vap = self._dp_dT_v(v_vap, T)
        pv_liq = self._dp_dv_T(v_liq, T)
        pv_vap = self._dp_dv_T(v_vap, T)
        if pv_liq == 0.0 or pv_vap == 0.0:
            return np.inf
        dv_liq_dT = (dp_sat_dT - pT_liq) / pv_liq
        dv_vap_dT = (dp_sat_dT - pT_vap) / pv_vap

        # At fixed overall v, differentiate x=(v-v_l)/(v_v-v_l).
        dx_dT = -((1.0 - x) * dv_liq_dT + x * dv_vap_dT) / delta_v

        # Along saturation, du_i/dT = cv_i + (T p_T - p) dv_i/dT.
        du_liq_dT = cv_liq + (T * pT_liq - p_sat) * dv_liq_dT
        du_vap_dT = cv_vap + (T * pT_vap - p_sat) * dv_vap_dT

        return (
            (1.0 - x) * du_liq_dT
            + x * du_vap_dT
            + dx_dT * (u_vap - u_liq)
        )

    def beta_p_from_vT(self, v, T):
        """Isobaric thermal expansion coefficient beta_p [1/K]."""
        self._validate_vT(v, T)
        if self._two_phase_data(v, T) is not None:
            return np.inf
        dp_dv = self._dp_dv_T(v, T)
        if dp_dv == 0.0:
            return np.inf
        return -self._dp_dT_v(v, T) / (v * dp_dv)

    def kappa_T_from_vT(self, v, T):
        """Isothermal compressibility kappa_T [1/Pa]."""
        self._validate_vT(v, T)
        if self._two_phase_data(v, T) is not None:
            return np.inf
        dp_dv = self._dp_dv_T(v, T)
        if dp_dv == 0.0:
            return np.inf
        return -1.0 / (v * dp_dv)

    def cp_from_vT(self, v, T):
        """Isobaric specific heat cp [J/(kg K)] from (v,T).

        The equilibrium two-phase value is singular (infinite) because heat
        can change vapor quality at constant saturation pressure/temperature.
        """
        self._validate_vT(v, T)
        if self._two_phase_data(v, T) is not None:
            return np.inf
        dp_dv = self._dp_dv_T(v, T)
        if dp_dv == 0.0:
            return np.inf
        cv = self._cv_single(v, T)
        beta_p = self.beta_p_from_vT(v, T)
        kappa_T = self.kappa_T_from_vT(v, T)
        return cv + v * T * beta_p**2 / kappa_T

    # ------------------------------------------------------------------
    # Input validation
    # ------------------------------------------------------------------
    def _validate_vT(self, v, T):
        if T <= 0.0:
            raise ValueError("Temperature must be positive")
        if v <= self.b:
            raise ValueError("Specific volume must exceed the RK covolume b")
