# ⚡ CampusEnergy Analytics (Built with Databricks)

**Build Without Boundaries** — An end-to-end campus electricity consumption analytics and anomaly detection pipeline built using **Databricks Free Edition**, **PySpark**, and **Delta Lake** (Medallion Architecture).

## Problem Statement
Educational campuses lose significant money every month due to unnoticed electricity wastage (left-on ACs, lab equipment, or faulty appliances). This project processes daily building-level energy logs to automatically detect abnormal power spikes, estimate electricity costs (INR), and summarize consumption across campus buildings.

## Architecture (Medallion Pattern on Databricks)
1. **Bronze Layer (`campus_energy_bronze`)**: Ingests raw 30-day electricity usage data across 5 campus buildings (`CSE_Block`, `Library`, `Hostel_A`, `Auditorium`, `Canteen`) into a Delta Table.
2. **Silver Layer (`campus_energy_silver`)**: Uses PySpark Window Functions to compute per-building average usage, standard deviation, and Z-score to flag **High Waste / Anomaly** days (`z_score > 1.8`) and calculate estimated cost (`₹8.5 / kWh`).
3. **Gold Layer (`campus_energy_gold`)**: Aggregates total energy usage, average daily kWh, total cost in INR, and total anomaly days per building with built-in Databricks visualization.

## Key Insights
- **Highest Consumer:** `Hostel_A` (`18,586.31 kWh`, est. `₹1,57,983.70`)
- **Anomalies Detected:** 4 abnormal usage days across the 30-day window (including a sharp spike in `CSE_Block` on `2026-11-20` at `1,029.25 kWh` and 2 anomaly days in `Canteen`).

## How I Used Databricks
- **Platform:** Databricks Free Edition (Serverless Compute)
- **Storage:** Databricks Delta Lake tables (`campus_energy_bronze`, `campus_energy_silver`, `campus_energy_gold`)
- **Processing:** PySpark DataFrames & Window Functions for statistical Z-score anomaly detection
- **Visualization:** Databricks built-in charting on the Gold Delta Table

## Screenshots / Proof
Add your screenshots in the `screenshots/` folder and update the filenames below:
- `screenshots/01_bronze_table.png` — Raw Delta Table (`campus_energy_bronze`, 150 rows)
- `screenshots/02_silver_anomalies.png` — Anomaly Detection output (`campus_energy_silver`)
- `screenshots/03_gold_chart.png` — Gold Summary Table & Visualization (`campus_energy_gold`)

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author
**Shrikesh Prakash Mundane**
