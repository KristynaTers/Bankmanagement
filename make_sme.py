"""Fictitious SME dataset of Musterbank AG for the Altman Z-score (Bank Management, FHNW).
50 unlisted corporate clients, financial years 2021 to 2025, amounts in CHF thousand.
Market value of equity = book value of equity x sector price-to-book ratio. The sector ratio is the
average of two companies listed on SIX Swiss Exchange (year-end values, companiesmarketcap.com,
retrieved 27 November 2026), rounded half up to two decimals."""
import numpy as np, pandas as pd

YEARS = [2021, 2022, 2023, 2024, 2025]
PB = {  # year-end price-to-book ratios 2021 to 2025
    "Machinery":    {"Komax": [3.67, 3.17, 2.63, 1.66, 0.9775], "Bystronic": [3.25, 1.83, 1.35, 1.01, 0.9075]},
    "Construction": {"Implenia": [1.10, 1.45, 0.9740, 0.8639, 1.87], "Arbonia": [1.36, 0.9032, 0.7148, 0.8287, 0.4971]},
    "Food":         {"Bell Food Group": [1.30, 1.01, 1.06, 1.04, 0.8680], "Emmi": [4.87, 3.26, 3.44, 3.50, 3.21]},
    "IT services":  {"Also": [3.91, 2.10, 3.17, 2.73, 2.24], "SoftwareOne": [3.52, 2.74, 3.97, 1.37, 1.98]},
}
from decimal import Decimal, ROUND_HALF_UP
def _r2(x): return float(Decimal(repr(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
PB_SECTOR = {s: np.array([_r2(round((a + b) / 2, 6)) for a, b in zip(*v.values())]) for s, v in PB.items()}

# sector profiles: asset turnover, EBIT margin, equity ratio, working capital ratio
PROFILE = {
    "Machinery":    dict(turn=1.00, margin=0.08, eq=0.45, wc=0.20),
    "Construction": dict(turn=1.40, margin=0.05, eq=0.35, wc=0.12),
    "Food":         dict(turn=1.60, margin=0.06, eq=0.40, wc=0.10),
    "IT services":  dict(turn=1.30, margin=0.09, eq=0.42, wc=0.15),
}

rng = np.random.default_rng(1968)
sectors = np.repeat(list(PROFILE), [13, 12, 12, 13])
n = len(sectors)
distressed = np.zeros(n, bool)
distressed[rng.choice(n, 9, replace=False)] = True

rows = []
for i in range(n):
    s, p = sectors[i], PROFILE[sectors[i]]
    ta = rng.uniform(5_000, 60_000)
    turn = p["turn"] * rng.uniform(0.8, 1.2)
    margin = p["margin"] * rng.uniform(0.6, 1.4)
    eq = p["eq"] * rng.uniform(0.8, 1.2)
    wc = p["wc"] * rng.uniform(0.6, 1.4)
    re_share = rng.uniform(0.5, 0.8)            # share of retained earnings in equity
    for t, y in enumerate(YEARS):
        g = 1 + rng.normal(0.02, 0.03)
        ta *= g
        if distressed[i]:                       # gradual deterioration
            k = t / 4
            m_t = margin * (1 - 1.6 * k) + rng.normal(0, 0.005)
            eq_t = eq * (1 - 0.65 * k)
            wc_t = wc * (1 - 1.5 * k)
            turn_t = turn * (1 - 0.25 * k)
        else:
            m_t = margin + rng.normal(0, 0.01)
            eq_t = eq * rng.uniform(0.95, 1.05)
            wc_t = wc * rng.uniform(0.85, 1.15)
            turn_t = turn * rng.uniform(0.95, 1.05)
        sales = ta * turn_t
        ebit = sales * m_t
        equity = ta * eq_t
        re = equity * re_share * (1 - 0.8 * (t / 4) * distressed[i])
        rows.append(dict(firm_id=i + 1, sector=s, year=y,
                         total_assets=round(ta), working_capital=round(ta * wc_t),
                         retained_earnings=round(re), ebit=round(ebit), sales=round(sales),
                         book_equity=round(equity)))

df = pd.DataFrame(rows)
df["total_liabilities"] = df.total_assets - df.book_equity
df["pb_sector"] = [PB_SECTOR[s][YEARS.index(y)] for s, y in zip(df.sector, df.year)]
df["market_equity"] = np.floor(df.book_equity * df.pb_sector + 0.5).astype(int)   # rounded half up
# default in 2026: high probability for distressed firms, very low for healthy firms
p_def = np.where(distressed, 0.85, 0.03)
default = (rng.random(n) < p_def).astype(int)
df["default_2026"] = default[df.firm_id - 1]
df.to_csv("sme_altman.csv", index=False, float_format="%.2f")
