"""Estimasi angka reproduksi dasar (R0) DBD dari parameter model dan dari data kasus."""
import numpy as np


def r0_from_params(params):
    """R0 = sqrt(m * beta_h * beta_v / (mu_v * gamma)) untuk model host-vector sederhana."""
    m, beta = params["m"], params["beta"]
    bh, bv = beta * params.get("c_h", 1.0), beta * params.get("c_v", 1.0)
    return float(np.sqrt(m * bh * bv / (params["mu_v"] * params["gamma"])))


def r0_from_cases(cases, serial_interval_months=1.0):
    """Perkiraan R dari laju pertumbuhan awal (metode Wallinga-Lipsitch)."""
    c = np.asarray(cases, dtype=float)
    c = c[c > 0]
    growth = np.diff(np.log(c)) if len(c) > 1 else np.array([0.0])
    r = float(np.median(growth[growth > 0])) if (growth > 0).any() else 0.0
    return float(np.exp(r * serial_interval_months))


if __name__ == "__main__":
    from host_vector_ode import DEFAULTS
    print("R0 dari parameter default:", round(r0_from_params(DEFAULTS), 2))
