# Assumptions

This project uses synthetic data and simplified business logic. It is designed for portfolio demonstration only and does not represent any real company, facility, contract, or market price.

## Data Assumptions

- All facilities, generators, counterparties, and transaction records are synthetic.
- Facilities are modeled as Massachusetts-based renewable energy or biogas facilities.
- Food waste generators are assigned estimated weekly food waste volumes.
- Generators above 0.5 tons per week are flagged as subject to organics diversion requirements in this demo.
- RNG, electricity, credit generation, and revenue values are generated using simplified synthetic formulas.
- Environmental credit prices are synthetic and do not represent real RIN, LCFS, REC, or carbon credit prices.

## Business Assumptions

- The analyst supports operations, finance, commercial, policy, and compliance teams.
- Feedstock intake affects production potential.
- Production can generate RNG, electricity, or environmental credits depending on facility type.
- Credit generation, verification, and sale may occur at different times.
- Revenue reconciliation compares expected revenue against booked revenue.
- Missing, late, or pending documents create audit and reporting risk.

## Limitations

- This project does not model real facility engineering, real environmental credit rules, or actual contract terms.
- The goal is to demonstrate data modeling, SQL analysis, exception reporting, and business interpretation.