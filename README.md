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
| `etp` | 1 = Exception to Policy (`ltv > 0.80` or `affordability > 0.333`) | 0/1 |

### How affordability is calculated

Swiss banks use imputed (kalkulatorische) costs, not the current mortgage rate:

- interest: 5 % of the loan amount
- maintenance and running costs: 1 % of the property value
- amortisation: the second mortgage (the part above 2/3 of the property value) repaid over 15 years

`affordability = (0.05 × loan_amount + 0.01 × property_value + max(0, loan_amount − 2/3 × property_value) / 15) / income`

The usual guidelines are an affordability of at most 1/3 and a loan-to-value of at most 80 %.
Loans outside the bank's own lending criteria are *Exceptions to Policy* (ETP). They are regulated in the
self-regulation of the Swiss Bankers Association (SBVg), which FINMA recognises as a minimum standard.

## Files

- `mortgages.csv`: the dataset
- `make_mortgages.py`: script that generated the dataset (seed 2026, fully reproducible)
