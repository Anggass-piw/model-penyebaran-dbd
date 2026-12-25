"""Plot dinamika DBD: kasus observasi vs model terkalibrasi dan curah hujan."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from fit_params import fit, load_cases

ROOT = Path(__file__).resolve().parents[1]


def make_plot(out=ROOT / "dbd_dynamics.png"):
    res = fit()
    df = load_cases()
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(df["month"], res["observed"], "o-", color="#1565c0", ms=3, label="kasus observasi")
    ax.plot(df["month"], res["predicted"], "-", color="#c62828", lw=2, label=f"model (beta={res['beta']}, R0={res['r0']})")
    ax2 = ax.twinx()
    ax2.bar(df["month"], df["rainfall_mm"], width=20, color="#90caf9", alpha=0.35, label="curah hujan")
    ax2.set_ylabel("Curah hujan (mm/bulan)", color="#1565c0")
    ax.set_ylabel("Kasus DBD per bulan"); ax.set_title("Dinamika DBD: Observasi vs Model Host-Vector")
    ax.legend(loc="upper left"); ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out, res


if __name__ == "__main__":
    out, res = make_plot()
    print("R0:", res["r0"], "| MAE kasus:", res["mae_cases"])
    print("gambar:", out)
