"""Kalibrasi parameter transmisi model DBD terhadap kasus bulanan observasi."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from host_vector_ode import simulate, DEFAULTS
from r0_estimator import r0_from_params

ROOT = Path(__file__).resolve().parents[1]
REPORT_RATE = 0.18


def load_cases():
    return pd.read_csv(ROOT / "data/kasus_dbd_bulanan.csv", parse_dates=["month"]).sort_values("month").reset_index(drop=True)


def fit(verbose=False):
    df = load_cases()
    pop = float(df["population"].iloc[0]); cases = df["cases"].to_numpy(dtype=float)
    burn = 12; months = len(cases) + burn - 1

    def residual(theta):
        beta = float(theta[0])
        _, y, _ = simulate(months=months, params={"beta": beta})
        pred = y[2, burn:] * pop * REPORT_RATE
        return (pred - cases) / 500.0

    fitres = least_squares(residual, x0=[0.5], bounds=([0.05], [3.0]), diff_step=0.02)
    beta = float(fitres.x[0])
    params = {**DEFAULTS, "beta": beta}
    _, y, _ = simulate(months=months, params=params)
    pred = y[2, burn:] * pop * REPORT_RATE
    mae = float(np.mean(np.abs(pred - cases))); rmse = float(np.sqrt(np.mean((pred - cases) ** 2)))
    return {"beta": round(beta, 4), "r0": round(r0_from_params(params), 3), "mae_cases": round(mae, 1),
            "rmse_cases": round(rmse, 1), "observed": cases, "predicted": pred, "dates": df["month"]}


if __name__ == "__main__":
    res = fit()
    print({k: res[k] for k in ("beta", "r0", "mae_cases", "rmse_cases")})
