# Table Relationships

This project models the renewable energy markets reporting workflow as a connected data system.

## Workflow

Generator  
→ Feedstock Load  
→ Facility  
→ Production  
→ Environmental Credit / Energy Sale  
→ Revenue Reconciliation  
→ Audit Documentation

## Main Table Relationships

### generators → feedstock_loads

Each generator can send multiple feedstock loads.

Join key:

`generators.generator_id = feedstock_loads.generator_id`

Business meaning:

This connects food waste sources to actual material received by facilities.

---

### facilities → feedstock_loads

Each facility receives multiple feedstock loads.

Join key:

`facilities.facility_id = feedstock_loads.facility_id`

Business meaning:

This helps track gross tons, accepted tons, rejected tons, and contamination issues by facility.

---

### facilities → production

Each facility has monthly production records.

Join key:

`facilities.facility_id = production.facility_id`

Business meaning:

This connects accepted feedstock to RNG, electricity, downtime, and production data quality.

---

### production → environmental_credits

Each facility-month can generate environmental credits.

Join keys:

`production.facility_id = environmental_credits.facility_id`  
`production.month = environmental_credits.month`

Business meaning:

This connects physical production to credit generation, verification, and sales status.

---

### facilities → offtake_contracts

Each facility may have energy or credit offtake agreements.

Join key:

`facilities.facility_id = offtake_contracts.facility_id`

Business meaning:

This connects production and credit output to counterparties, pricing terms, contract volume, and amendments.

---

### facilities → revenue_reconciliation

Each facility has monthly expected and booked revenue records.

Join key:

`facilities.facility_id = revenue_reconciliation.facility_id`

Business meaning:

This helps identify revenue variance and records requiring finance review.

---

### facilities → audit_documents

Each facility has monthly compliance and audit documents.

Join key:

`facilities.facility_id = audit_documents.facility_id`

Business meaning:

This tracks missing, late, pending, or received documents for audit readiness.