"""Model ODE penularan DBD host-vector (SEIR manusia + SEI vektor)."""
import numpy as np
from scipy.integrate import solve_ivp

DEFAULTS = {"beta": 0.55, "m": 1.6, "c_h": 1.0, "c_v": 1.0, "sigma_h": 4.0, "gamma": 4.0,
            "sigma_v": 2.0, "mu_v": 1.5, "season_amp": 0.35, "season_phase": 1.0}


def rhs(t, y, p):
    Sh, Eh, Ih, Rh, Sv, Ev, Iv = y
    season = 1 + p["season_amp"] * np.sin(2 * np.pi * (t + p["season_phase"]) / 12.0)
    bh = p["beta"] * p["c_h"] * season
    bv = p["beta"] * p["c_v"] * season
    inf_h = bh * Sh * Iv
    inf_v = bv * Sv * Ih
    dSh = -inf_h
    dEh = inf_h - p["sigma_h"] * Eh
    dIh = p["sigma_h"] * Eh - p["gamma"] * Ih
    dRh = p["gamma"] * Ih
    dSv = p["mu_v"] * (p["m"] - Sv) - inf_v
    dEv = inf_v - (p["sigma_v"] + p["mu_v"]) * Ev
    dIv = p["sigma_v"] * Ev - p["mu_v"] * Iv
    return [dSh, dEh, dIh, dRh, dSv, dEv, dIv]


def simulate(months=96, params=None, y0=None):
    p = {**DEFAULTS, **(params or {})}
    if y0 is None:
        y0 = [0.999, 0.0, 0.001, 0.0, p["m"], 0.0, 0.0]
    t_eval = np.arange(months + 1, dtype=float)
    sol = solve_ivp(rhs, (0, months), y0, args=(p,), t_eval=t_eval, method="RK45", max_step=0.25, rtol=1e-6)
    return sol.t, sol.y, p


if __name__ == "__main__":
    t, y, p = simulate(24)
    print("puncak infeksi manusia (proporsi):", round(float(y[2].max()), 4), "pada bulan", round(float(t[int(y[2].argmax())]), 1))
