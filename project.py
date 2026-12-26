# AI CUSTOMER SUPPORT PERFORMANCE LOG
# Uses basic Python, Pandas and Matplotlib
import os
import sys
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Show every column when printing tables (otherwise Pandas hides some as "...")
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

def get_project_folder():
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent

def main():
    folder = get_project_folder()
    csv_path = folder / "customer_support_data.csv"
    if not csv_path.exists():
        print("ERROR: Keep customer_support_data.csv beside project.py or project.exe.")
        input("Press Enter to close...")
        return
    df = pd.read_csv(csv_path)
    required = ["Interaction_ID", "Query_Type", "Response_Time_Sec", "Resolution_Status", "Customer_Rating", "Number_of_Interactions"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        print("Missing CSV columns:", ", ".join(missing))
        input("Press Enter to close...")
        return

    print("=" * 60)
    print("AI CUSTOMER SUPPORT PERFORMANCE LOG")
    print("=" * 60)
    print("\nFIRST FIVE RECORDS")
    print(df.head())
    print("\nTOTAL SUPPORT CASES:", len(df))
    print("TOTAL INTERACTIONS:", df["Number_of_Interactions"].sum())

    resolved = len(df[df["Resolution_Status"] == "Resolved"])
    unresolved = len(df[df["Resolution_Status"] == "Unresolved"])
    print("\nRESOLVED CASES:", resolved)
    print("UNRESOLVED CASES:", unresolved)
    resolution_rate = (resolved / len(df) * 100) if len(df) else 0
    print("RESOLUTION RATE:", round(resolution_rate, 2), "%")

    average_response = df["Response_Time_Sec"].mean()
    average_rating = df["Customer_Rating"].mean()
    print("AVERAGE RESPONSE TIME:", round(average_response, 2), "seconds")
    print("AVERAGE CUSTOMER RATING:", round(average_rating, 2), "out of 5")

    query_count = df.groupby("Query_Type")["Interaction_ID"].count()
    resolved_by_type = df[df["Resolution_Status"] == "Resolved"].groupby("Query_Type")["Interaction_ID"].count()
    unresolved_by_type = df[df["Resolution_Status"] == "Unresolved"].groupby("Query_Type")["Interaction_ID"].count()
    average_response_by_type = df.groupby("Query_Type")["Response_Time_Sec"].mean()
    average_rating_by_type = df.groupby("Query_Type")["Customer_Rating"].mean()
    interactions_by_type = df.groupby("Query_Type")["Number_of_Interactions"].sum()

    summary = pd.DataFrame({
        "Total_Cases": query_count,
        "Resolved_Cases": resolved_by_type,
        "Unresolved_Cases": unresolved_by_type,
        "Average_Response_Time": average_response_by_type,
        "Average_Customer_Rating": average_rating_by_type,
        "Total_Interactions": interactions_by_type
    }).fillna(0)
    summary["Resolution_Rate_Percent"] = summary["Resolved_Cases"] / summary["Total_Cases"] * 100
    summary = summary.round(2)
    print("\nQUERY TYPE PERFORMANCE")
    print(summary)
    summary.to_csv(folder / "query_type_analysis.csv")

    print("\nCUSTOMER RATINGS OF 2 OR BELOW")
    print(df[df["Customer_Rating"] <= 2])
    print("\nRESPONSE TIMES GREATER THAN 5 SECONDS")
    print(df[df["Response_Time_Sec"] > 5])

    charts = folder / "charts"
    os.makedirs(charts, exist_ok=True)
    query_count.plot(kind="bar", title="Customer Support Cases by Query Type")
    plt.xlabel("Query Type"); plt.ylabel("Number of Cases"); plt.tight_layout()
    plt.savefig(charts / "01_query_types.png"); plt.show(); plt.close()
    df["Resolution_Status"].value_counts().plot(kind="bar", title="Resolved and Unresolved Queries")
    plt.xlabel("Resolution Status"); plt.ylabel("Number of Cases"); plt.tight_layout()
    plt.savefig(charts / "02_resolution_status.png"); plt.show(); plt.close()
    average_response_by_type.plot(kind="bar", title="Average Response Time by Query Type")
    plt.xlabel("Query Type"); plt.ylabel("Response Time (seconds)"); plt.tight_layout()
    plt.savefig(charts / "03_average_response_time.png"); plt.show(); plt.close()
    average_rating_by_type.plot(kind="bar", title="Average Customer Rating by Query Type")
    plt.xlabel("Query Type"); plt.ylabel("Average Rating"); plt.ylim(0, 5); plt.tight_layout()
    plt.savefig(charts / "04_customer_ratings.png"); plt.show(); plt.close()
    summary["Resolution_Rate_Percent"].plot(kind="bar", title="Resolution Rate by Query Type")
    plt.xlabel("Query Type"); plt.ylabel("Resolution Rate (%)"); plt.ylim(0, 100); plt.tight_layout()
    plt.savefig(charts / "05_resolution_rate_by_type.png"); plt.show(); plt.close()

    print("\nOBSERVATIONS")
    print("Most common query type:", query_count.idxmax())
    print("Query type with the highest average response time:", average_response_by_type.idxmax())
    print("Query type with the highest average rating:", average_rating_by_type.idxmax())
    print("\nAnalysis completed successfully.")
    input("\nPress Enter to close...")

if __name__ == "__main__":
    main()
