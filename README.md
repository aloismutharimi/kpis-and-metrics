# Retail Business KPIs & Metrics Dashboard

An automated Python script that calculates and compares weekly Key Performance Indicators (KPIs) for a retail business. This project uses a localized Kenyan dataset (prices in KES, payments via Mpesa/Card/Cash) to simulate a real-world business intelligence report.

## The Business Problem
A retail manager needs to know: *"Are we doing better this week than last week?"* Staring at a raw CSV of 500 transactions does not answer that question. The manager needs a clean, high-level summary of revenue, transactions, average basket value, and units sold.

## The Solution
This script splits the dataset into two distinct time periods (Previous vs. Current) using the median date. It then calculates the four most critical retail KPIs and generates plain-language insights.

### The Key Findings (from the generated data)
Based on the latest period (Sept 9 - Sept 13) compared to the previous period (Sept 5 - Sept 9):
1. **Revenue:** Dropped by **15.8%**. 
2. **Transactions:** Dropped by **6.6%**.
3. **Average Basket Value:** Dropped by **9.9%**.
4. **Units Sold:** Increased by **0.9%**.

**💡 The Insight:** Revenue fell, but total units sold slightly increased. This means customers are buying *more items*, but choosing *cheaper products*. The business needs to investigate its product mix and run promotions on higher-margin items to recover the average basket value.

## How to Run
1. Install requirements:
   ```bash
   python -m pip install pandas
   ```
2. Ensure `retail_pos_kenya.csv` is in the same folder.
3. Run the script:
    ```bash
    python kpi_summary.py
    ```
4. The script will output the KPI table to the terminal and save a `kpi_summary.csv` file.

## Sample Terminal Output
![Screenshot of Output on the Terminal.](terminal_output.png)
<p align="center"><em>A screenshot of sample terminal output</em></p>
