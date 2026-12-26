# AI CUSTOMER SUPPORT PERFORMANCE LOG
# Uses basic Python, Pandas and Matplotlib

import pandas as pd
import matplotlib.pyplot as plt
import os

# Read the customer support data
df = pd.read_csv("customer_support_data.csv")

print("=" * 60)
print("AI CUSTOMER SUPPORT PERFORMANCE LOG")
print("=" * 60)

# Display the first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# Display basic information
print("\nTOTAL SUPPORT CASES:", len(df))
print("TOTAL INTERACTIONS:", df["Number_of_Interactions"].sum())

# Count resolved and unresolved cases
resolved = len(df[df["Resolution_Status"] == "Resolved"])
unresolved = len(df[df["Resolution_Status"] == "Unresolved"])

print("\nRESOLVED CASES:", resolved)
print("UNRESOLVED CASES:", unresolved)

# Calculate resolution rate
if len(df) > 0:
    resolution_rate = (resolved / len(df)) * 100
else:
    resolution_rate = 0

print("RESOLUTION RATE:", round(resolution_rate, 2), "%")

# Calculate average response time and rating
average_response = df["Response_Time_Sec"].mean()
average_rating = df["Customer_Rating"].mean()

print("AVERAGE RESPONSE TIME:", round(average_response, 2), "seconds")
print("AVERAGE CUSTOMER RATING:", round(average_rating, 2), "out of 5")

# Group data by query type
query_count = df.groupby("Query_Type")["Interaction_ID"].count()
resolved_by_type = df[df["Resolution_Status"] == "Resolved"].groupby("Query_Type")["Interaction_ID"].count()
unresolved_by_type = df[df["Resolution_Status"] == "Unresolved"].groupby("Query_Type")["Interaction_ID"].count()
average_response_by_type = df.groupby("Query_Type")["Response_Time_Sec"].mean()
average_rating_by_type = df.groupby("Query_Type")["Customer_Rating"].mean()
interactions_by_type = df.groupby("Query_Type")["Number_of_Interactions"].sum()

# Create a summary table
summary = pd.DataFrame({
    "Total_Cases": query_count,
    "Resolved_Cases": resolved_by_type,
    "Unresolved_Cases": unresolved_by_type,
    "Average_Response_Time": average_response_by_type,
    "Average_Customer_Rating": average_rating_by_type,
    "Total_Interactions": interactions_by_type
})

summary = summary.fillna(0)
summary["Resolution_Rate_Percent"] = (
    summary["Resolved_Cases"] / summary["Total_Cases"] * 100
)
summary = summary.round(2)

print("\nQUERY TYPE PERFORMANCE")
print(summary)

# Save the summary to a CSV file
summary.to_csv("query_type_analysis.csv")
print("\nQuery type summary saved.")

# Find low ratings and slow responses
print("\nCUSTOMER RATINGS OF 2 OR BELOW")
low_ratings = df[df["Customer_Rating"] <= 2]
print(low_ratings)

print("\nRESPONSE TIMES GREATER THAN 5 SECONDS")
slow_responses = df[df["Response_Time_Sec"] > 5]
print(slow_responses)

# Create a folder to save graphs
if not os.path.exists("charts"):
    os.mkdir("charts")

# Graph 1: Number of cases by query type
query_count.plot(kind="bar", title="Customer Support Cases by Query Type")
plt.xlabel("Query Type")
plt.ylabel("Number of Cases")
plt.tight_layout()
plt.savefig("charts/01_query_types.png")
plt.show()

# Graph 2: Resolved and unresolved cases
status_count = df["Resolution_Status"].value_counts()
status_count.plot(kind="bar", title="Resolved and Unresolved Queries")
plt.xlabel("Resolution Status")
plt.ylabel("Number of Cases")
plt.tight_layout()
plt.savefig("charts/02_resolution_status.png")
plt.show()

# Graph 3: Average response time by query type
average_response_by_type.plot(
    kind="bar", title="Average Response Time by Query Type"
)
plt.xlabel("Query Type")
plt.ylabel("Response Time (seconds)")
plt.tight_layout()
plt.savefig("charts/03_average_response_time.png")
plt.show()

# Graph 4: Average customer rating by query type
average_rating_by_type.plot(
    kind="bar", title="Average Customer Rating by Query Type"
)
plt.xlabel("Query Type")
plt.ylabel("Average Rating")
plt.ylim(0, 5)
plt.tight_layout()
plt.savefig("charts/04_customer_ratings.png")
plt.show()

# Graph 5: Resolution rate by query type
summary["Resolution_Rate_Percent"].plot(
    kind="bar", title="Resolution Rate by Query Type"
)
plt.xlabel("Query Type")
plt.ylabel("Resolution Rate (%)")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig("charts/05_resolution_rate_by_type.png")
plt.show()

# Display observations
print("\nOBSERVATIONS")
print("Most common query type:", query_count.idxmax())
print("Query type with the highest average response time:",
      average_response_by_type.idxmax())
print("Query type with the highest average rating:",
      average_rating_by_type.idxmax())

print("\nAnalysis completed successfully.")
