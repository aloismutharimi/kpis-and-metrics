import pandas as pd

def build_kpi_summary(filepath):
    # 1. Load the data
    df = pd.read_csv(filepath)
    df["datetime"] = pd.to_datetime(df["datetime"])
    
    # 2. Define the periods (Split by the median date in the dataset)
    median_date = df["datetime"].median()
    
    prev_df = df[df["datetime"] < median_date]
    curr_df = df[df["datetime"] >= median_date]

    print(f"📅 Previous Period: {prev_df['datetime'].min().date()} to {prev_df['datetime'].max().date()}")
    print(f"📅 Current Period:  {curr_df['datetime'].min().date()} to {curr_df['datetime'].max().date()}")
    print("-" * 60)

    # 3. Helper function to calculate a KPI
    def calculate_kpi(metric_name, prev_value, curr_value, unit="KES"):
        change = curr_value - prev_value
        pct_change = (change / prev_value * 100) if prev_value != 0 else 0
        
        direction = "↑" if change > 0 else "↓" if change < 0 else "→"
        curr_str = f"{unit} {curr_value:,.2f}" if unit == "KES" else f"{curr_value:,.0f}"
        prev_str = f"{unit} {prev_value:,.2f}" if unit == "KES" else f"{prev_value:,.0f}"
        change_str = f"{direction} {abs(pct_change):.1f}%"
        
        return {
            "Metric": metric_name,
            "Current Period": curr_str,
            "Previous Period": prev_str,
            "Change": change_str,
            "Raw_Change": change
        }

    # 4. Calculate the Metrics
    kpis = []

    # A. Total Revenue
    rev_prev = prev_df["line_total"].sum()
    rev_curr = curr_df["line_total"].sum()
    kpis.append(calculate_kpi("Total Revenue", rev_prev, rev_curr))

    # B. Total Transactions
    tx_prev = prev_df["transaction_id"].nunique()
    tx_curr = curr_df["transaction_id"].nunique()
    kpis.append(calculate_kpi("Total Transactions", tx_prev, tx_curr, unit=""))

    # C. Average Basket Value
    aov_prev = rev_prev / tx_prev if tx_prev > 0 else 0
    aov_curr = rev_curr / tx_curr if tx_curr > 0 else 0
    kpis.append(calculate_kpi("Average Basket Value", aov_prev, aov_curr))

    # D. Total Units Sold
    units_prev = prev_df["quantity"].sum()
    units_curr = curr_df["quantity"].sum()
    kpis.append(calculate_kpi("Total Units Sold", units_prev, units_curr, unit=""))

    # 5. Generate Insights
    insights = []
    rev_kpi = kpis[0]
    if rev_kpi["Raw_Change"] > 0:
        insights.append(f"Revenue increased by {rev_kpi['Change']} in the current period, indicating a positive sales trend.")
    else:
        insights.append(f"Revenue dropped by {rev_kpi['Change']} in the current period, requiring attention.")

    aov_kpi = kpis[2]
    if aov_kpi["Raw_Change"] > 0:
        insights.append("Average Basket Value is up, meaning customers are spending more per visit.")
    else:
        insights.append("Average Basket Value is down, suggesting customers are buying fewer items per visit.")

    # 6. Create the Final DataFrame
    kpi_df = pd.DataFrame(kpis)
    
    print("\n" + "=" * 80)
    print(" 📊 RETAIL KPI SUMMARY TABLE 📊 ".center(80, "="))
    print("=" * 80)
    
    display_df = kpi_df.drop(columns=["Raw_Change"])
    print(display_df.to_string(index=False))
    
    print("\n" + "=" * 80)
    print(" 💡 PLAIN-LANGUAGE INSIGHTS 💡 ")
    print("=" * 80)
    for insight in insights:
        print(f"• {insight}")

    kpi_df.drop(columns=["Raw_Change"]).to_csv("kpi_summary.csv", index=False)
    print("\n✅ KPI summary saved to 'kpi_summary.csv'")

if __name__ == "__main__":
    build_kpi_summary("retail_pos_kenya.csv")