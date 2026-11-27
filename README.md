# Bank Management (FHNW)

Course materials for the credit risk part of *Bank Management*, Prof. Dr. Kristyna Ters, FHNW School of Business.

All data in this repository are **fictitious** and were simulated for teaching purposes.

## Dataset `mortgages.csv`

2,000 residential mortgage loans of the fictitious *Musterbank AG*, a Swiss retail bank.
Each row is one loan. `default` records whether the borrower defaulted within 12 months.

> **Note:** The default rate (about 5 %) is deliberately higher than in the Swiss mortgage market,
> where it is far below 1 %. With a realistic rate there would be too few defaults to estimate the models.

| Variable | Description | Unit |
|---|---|---|
| `loan_id` | Loan identifier | |
| `default` | 1 = default within 12 months, 0 = no default | 0/1 |
| `ltv` | Loan-to-value (Belehnung): `loan_amount / property_value` | ratio |
| `affordability` | Affordability (Tragbarkeit): imputed annual costs / gross income | ratio |
| `debt_enforcement` | 1 = entry in the debt enforcement register (Betreibungsregister) | 0/1 |
| `employment` | `unbefristet` (permanent), `befristet` (fixed-term), `selbstaendig` (self-employed) | category |
| `property_type` | `STWE` (condominium, Stockwerkeigentum), `EFH` (single-family house) | category |
| `property_value` | Market value of the property | CHF |
| `loan_amount` | Mortgage amount | CHF |
| `income` | Gross annual household income | CHF |
| `etp` | 1 = Exception to Policy (`ltv > 0.80` or `affordability > 0.333`, on the published 3-decimal values) | 0/1 |

### How affordability is calculated

Swiss banks use imputed (kalkulatorische) costs, not the current mortgage rate:

- interest: 5 % of the loan amount
- maintenance and running costs: 1 % of the property value
- amortisation: the second mortgage (the part above 2/3 of the property value) repaid over 15 years

`affordability = (0.05 × loan_amount + 0.01 × property_value + max(0, loan_amount − 2/3 × property_value) / 15) / income`

The usual guidelines are an affordability of at most 1/3 and a loan-to-value of at most 80 %.
Loans outside the bank's own lending criteria are *Exceptions to Policy* (ETP). They are regulated in the
self-regulation of the Swiss Bankers Association (SBVg), which FINMA recognises as a minimum standard.

## Dataset `sme_altman.csv`

50 unlisted small and medium-sized corporate clients (SMEs) of *Musterbank AG* in four sectors,
financial years 2021 to 2025 (250 rows, one row per firm and year). Amounts in CHF thousand.
`default_2026` records whether the firm defaulted in 2026.

| Variable | Description | Unit |
|---|---|---|
| `firm_id` | Firm identifier | |
| `sector` | `Machinery`, `Construction`, `Food`, `IT services` | category |
| `year` | Financial year | |
| `total_assets` | Total assets (book value) | CHF thousand |
| `working_capital` | Current assets minus current liabilities | CHF thousand |
| `retained_earnings` | Retained earnings | CHF thousand |
| `ebit` | Earnings before interest and taxes | CHF thousand |
| `sales` | Net sales | CHF thousand |
| `book_equity` | Book value of equity | CHF thousand |
| `total_liabilities` | Book value of total liabilities (`total_assets − book_equity`) | CHF thousand |
| `pb_sector` | Sector price-to-book ratio at year end (see below) | ratio |
| `market_equity` | Estimated market value of equity: `book_equity × pb_sector`, rounded half up | CHF thousand |
| `default_2026` | 1 = default in 2026, 0 = no default | 0/1 |

### Estimating the market value of equity

The firms are not listed, so their market value of equity is not observable. It is estimated with the
year-end price-to-book ratio of the sector. The sector ratio is the average of two companies listed on
SIX Swiss Exchange (year-end values, source: companiesmarketcap.com, retrieved 27 November 2026), rounded half up to two decimals:

| Sector | Listed companies | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| Machinery | Komax, Bystronic | 3.46 | 2.50 | 1.99 | 1.34 | 0.94 |
| Construction | Implenia, Arbonia | 1.23 | 1.18 | 0.84 | 0.85 | 1.18 |
| Food | Bell Food Group, Emmi | 3.09 | 2.14 | 2.25 | 2.27 | 2.04 |
| IT services | Also, SoftwareOne | 3.72 | 2.42 | 3.57 | 2.05 | 2.11 |

### Altman Z-score (Altman, 1968)

`Z = 1.2 X1 + 1.4 X2 + 3.3 X3 + 0.6 X4 + 1.0 X5` with
X1 = working capital / total assets, X2 = retained earnings / total assets, X3 = EBIT / total assets,
X4 = market value of equity / book value of total liabilities, X5 = sales / total assets.
Zones: Z < 1.81 distress, 1.81 ≤ Z < 2.99 grey, Z ≥ 2.99 safe.

The original model was estimated for listed manufacturing firms. Here the market value of equity of the unlisted
firms is approximated with sector price-to-book ratios. For private firms, Altman's Z′-score (1983), which uses the
book value of equity, is the standard variant.

`sme_altman_exercise.csv` contains the five ratios (rounded to two decimals) for five firms of the
dataset over the five years (25 rows), for the exercise by hand.

## Files

- `mortgages.csv`: mortgage dataset
- `make_mortgages.py`: script that generated the mortgage dataset (seed 2026, fully reproducible)
- `sme_altman.csv`: SME dataset
- `sme_altman_exercise.csv`: ratios for the exercise by hand
- `make_sme.py`: script that generated the SME dataset (seed 1968, fully reproducible)
- `binary_response_models.ipynb`: Colab notebook for the handout Binary Response Models
- `altman_z_score.ipynb`: Colab notebook for the handout Credit Risk (Altman Z-score)
