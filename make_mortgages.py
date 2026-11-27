"""Fiktiver Hypotheken-Datensatz der Musterbank AG (Bank Management, FHNW).
Erzeugt mortgages.csv mit 2000 Krediten. Didaktisch erhöhte Ausfallrate (~5 %)."""
import numpy as np, pandas as pd

rng = np.random.default_rng(2026)
n = 2000

prop_type = rng.choice(["STWE", "EFH"], n, p=[0.6, 0.4])          # Stockwerkeigentum / Einfamilienhaus
median_val = np.where(prop_type == "STWE", 900_000, 1_300_000)
value = np.round(median_val * np.exp(rng.normal(0, 0.30, n)), -3)

ltv = np.clip(rng.beta(16, 7, n) * 0.93, 0.40, 0.90)              # Belehnung
loan = np.round(value * ltv, -3)
ltv = loan / value

# kalkulatorische Kosten: 5 % Zins, 1 % Nebenkosten, Amortisation 2. Hypothek (> 2/3) in 15 Jahren
cost = 0.05 * loan + 0.01 * value + np.maximum(0, loan - 2 / 3 * value) / 15
trag_target = np.clip(rng.normal(0.26, 0.04, n), 0.12, 0.45)
income = np.round(cost / trag_target, -3)                          # Bruttoeinkommen
afford = cost / income                                              # Tragbarkeit

employment = rng.choice(["unbefristet", "befristet", "selbstaendig"], n, p=[0.73, 0.10, 0.17])
debt_enf = (rng.random(n) < 0.06).astype(int)                       # Betreibung ja/nein
# Exception to Policy, definiert auf den publizierten (gerundeten) Werten
etp = ((ltv.round(3) > 0.80) | (afford.round(3) > 0.333)).astype(int)

z = (-3.3 + 9 * (ltv - 0.70) + 11 * (afford - 0.27) + 1.6 * debt_enf
     + 1.0 * (employment == "befristet") + 0.8 * (employment == "selbstaendig"))
default = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)

df = pd.DataFrame({
    "loan_id": np.arange(1, n + 1),
    "default": default,
    "ltv": ltv.round(3),
    "affordability": afford.round(3),
    "debt_enforcement": debt_enf,
    "employment": employment,
    "property_type": prop_type,
    "property_value": value.astype(int),
    "loan_amount": loan.astype(int),
    "income": income.astype(int),
    "etp": etp,
})
df.to_csv("mortgages.csv", index=False)
