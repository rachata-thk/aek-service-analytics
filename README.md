# Aek Service — Auto Air & Electrical Analytics

A data analytics portfolio project simulating **500 automotive repair service records** (2025–2026) for an auto air conditioning and electrical repair shop. All records are synthetically generated in Python to comply with **PDPA** privacy standards while modeling realistic business operations.

## 🎯 Project Scope & Highlights
- **Operational Tracking & Warranty Resolution:** Replaced paper logs with structured tracking of service timestamps, vehicle specs (`car_brand`, `car_model`), and mileage deltas (`mileage_in`) to verify warranty eligibility (`warranty_months`, `is_warranty_claim`).
- **Profitability & Demand Analysis:** Simulated seasonal demand (March–May summer peak and weekend spikes) across air conditioning and electrical services, evaluating part costs vs. total service prices.
- **Risk & Customer Insights:** Modeled repeat customer segments, receipt issuance, payment statuses (identifying bad debt risk among walk-in customers), traffic sources, and nearby shop confusion incidents.

## 🛠 Tools & Technologies
- **Data Generation:** Python (`csv`, `random`, `datetime`)
- **Data Analysis & Visualization:** Microsoft Excel (PivotTables & Charts)
- **Dataset Format:** CSV (UTF-8 with BOM, 500 records across 120 simulated vehicles)

## 📂 Repository Contents
* **[Analysis Workbook (Excel)](./aek_service_analysis.xlsx)** — PivotTables and charts covering service profitability, Peak/Off-Peak demand, warranty claims, bad debt risks, and shop confusion factors.
* **[Simulated Dataset (CSV)](./aek_service_mock_500.csv)** — 500 synthetic repair job records spanning January 2025 to December 2026.
* **[Data Generation Script (Python)](./generate_mock_data.py)** — Reproducible script (`random.seed(42)`) used to generate the PDPA-compliant mock dataset.

## 🗄️ Raw Data Preview
Sample raw data table (500 records, 23 columns) structured to replace paper logs and support profitability, warranty expiry, and repeat-visit tracking.

![Raw Data Preview](./00_raw_data_preview.png)

## 📊 Dashboard Preview

### 1. Service Profitability
![Service Profitability](./01_service_profitability.png)

### 2. Daily Demand (Peak vs Off-Peak)
![Daily Demand (Peak vs Off-Peak)](./02_daily_demand.png)

### 3. Warranty Claim Rate
![Warranty Claim Rate](./03_warranty_claim_rate.png)

### 4. Bad Debt Risk by Segment
![Bad Debt Risk by Segment](./04_bad_debt_risk_by_segment.png)

### 5. Shop Confusion by Traffic Source
![Shop Confusion by Traffic Source](./05_shop_confusion_by_traffic_source.png)
