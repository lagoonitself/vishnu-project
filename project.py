# AI CUSTOMER SUPPORT PERFORMANCE LOG
# A menu driven project using Python, Pandas (Series and DataFrame) and Matplotlib

import os
import sys
import pandas as pd
import matplotlib.pyplot as plt

# Work in the folder that holds this program, so the CSV file is always found
if getattr(sys, "frozen", False):          # running as project.exe
    os.chdir(os.path.dirname(sys.executable))
else:                                      # running as project.py
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Show all columns when a table is printed
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# ---------- Read the data ----------
if not os.path.exists("ai_customer_support_data.csv"):
    print("ai_customer_support_data.csv was not found.")
    print("Extract the ZIP file and keep the CSV file beside this program.")
    input("Press Enter to close...")
    sys.exit()

df = pd.read_csv("ai_customer_support_data.csv")

# ---------- Series used by the program ----------
# A Series is one column of values, each with a label (index)
groups = df.groupby("Query_Type")
cases = groups["Interaction_ID"].count()
average_time = groups["Response_Time_Sec"].mean().round(2)
average_rating = groups["Customer_Rating"].mean().round(2)
total_interactions = groups["Number_of_Interactions"].sum()
resolved_cases = df[df["Resolution_Status"] == "Resolved"].groupby("Query_Type")["Interaction_ID"].count()
resolved_cases = resolved_cases.reindex(cases.index, fill_value=0)
resolution_rate = (resolved_cases / cases * 100).round(2)


# ---------- Menu option 1 ----------
def show_records():
    print("\nFIRST FIVE RECORDS")
    print(df.head())
    print("\nLAST FIVE RECORDS")
    print(df.tail())


# ---------- Menu option 2 ----------
def show_summary():
    resolved = resolved_cases.sum()
    print("\nOVERALL SUMMARY")
    print("Total support cases    :", len(df))
    print("Total interactions     :", df["Number_of_Interactions"].sum())
    print("Resolved cases         :", resolved)
    print("Unresolved cases       :", len(df) - resolved)
    print("Resolution rate        :", round(resolved / len(df) * 100, 2), "%")
    print("Average response time  :", round(df["Response_Time_Sec"].mean(), 2), "seconds")
    print("Average customer rating:", round(df["Customer_Rating"].mean(), 2), "out of 5")
    print("\nMost common query type :", cases.idxmax())
    print("Slowest query type     :", average_time.idxmax())
    print("Best rated query type  :", average_rating.idxmax())


# ---------- Menu option 3 ----------
def show_series():
    print("\nSERIES: NUMBER OF CASES FOR EACH QUERY TYPE")
    print(cases)
    print("\nFirst three values - head(3)")
    print(cases.head(3))
    print("\nLast three values - tail(3)")
    print(cases.tail(3))
    print("\nValue for one label - cases['Refund']")
    print(cases["Refund"])
    print("\nValues greater than 7 - cases[cases > 7]")
    print(cases[cases > 7])
    print("\nSorted from highest to lowest - sort_values()")
    print(cases.sort_values(ascending=False))


# ---------- Menu option 4 ----------
def show_report():
    report = pd.DataFrame({
        "Cases": cases,
        "Resolved": resolved_cases,
        "Unresolved": cases - resolved_cases,
        "Avg_Time_Sec": average_time,
        "Avg_Rating": average_rating,
        "Interactions": total_interactions,
        "Resolved_Percent": resolution_rate
    })
    print("\nQUERY TYPE REPORT")
    print(report)
    try:
        report.to_csv("query_type_analysis.csv")
        print("\nSaved as query_type_analysis.csv")
    except PermissionError:
        print("\nNot saved. Close query_type_analysis.csv in Excel and try again.")


# ---------- Menu option 5 ----------
def show_problem_cases():
    print("\nCUSTOMER RATINGS OF 2 OR BELOW")
    print(df[df["Customer_Rating"] <= 2])
    print("\nRESPONSE TIMES GREATER THAN 5 SECONDS")
    print(df[df["Response_Time_Sec"] > 5])


# ---------- Graphs ----------
def finish_graph(title, x_label, y_label, file_name):
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.tight_layout()
    os.makedirs("charts", exist_ok=True)
    plt.savefig("charts/" + file_name)
    print("\nGraph saved as charts/" + file_name)
    print("Close the graph window to continue.")
    plt.show()
    plt.close()


def graph_cases():                         # Graph 1: bar graph
    plt.figure(figsize=(9, 5))
    plt.bar(cases.index, cases.values)
    plt.xticks(rotation=30)
    finish_graph("Support Cases by Query Type", "Query Type", "Number of Cases",
                 "1_cases_bar.png")


def graph_response_time():                 # Graph 2: line graph
    plt.figure(figsize=(9, 5))
    plt.plot(average_time.index, average_time.values, marker="o")
    plt.xticks(rotation=30)
    plt.ylim(0, 10)
    finish_graph("Average Response Time by Query Type", "Query Type", "Seconds",
                 "2_response_time_line.png")


def graph_ratings():                       # Graph 3: histogram
    plt.figure(figsize=(9, 5))
    plt.hist(df["Customer_Rating"], bins=[0.5, 1.5, 2.5, 3.5, 4.5, 5.5], edgecolor="black")
    plt.xticks([1, 2, 3, 4, 5])
    finish_graph("Distribution of Customer Ratings", "Customer Rating", "Number of Cases",
                 "3_ratings_histogram.png")


def graph_resolution_rate():               # Graph 4: horizontal bar graph
    plt.figure(figsize=(9, 5))
    plt.barh(resolution_rate.index, resolution_rate.values, color="green")
    plt.xlim(0, 100)
    finish_graph("Resolution Rate by Query Type", "Resolved (%)", "Query Type",
                 "4_resolution_rate_barh.png")


def graph_menu():
    graphs = {"1": graph_cases, "2": graph_response_time,
              "3": graph_ratings, "4": graph_resolution_rate}
    while True:
        print("\n------ GRAPH MENU ------")
        print("1. Cases by query type       (bar graph)")
        print("2. Average response time     (line graph)")
        print("3. Customer ratings          (histogram)")
        print("4. Resolution rate           (horizontal bar graph)")
        print("5. Show all four graphs")
        print("0. Back to main menu")
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            break
        elif choice == "5":
            for draw in graphs.values():
                draw()
        elif choice in graphs:
            graphs[choice]()
        else:
            print("Invalid choice. Enter a number from 0 to 5.")


# ---------- Main menu ----------
options = {"1": show_records, "2": show_summary, "3": show_series,
           "4": show_report, "5": show_problem_cases, "6": graph_menu}

while True:
    print("\n" + "=" * 45)
    print("   AI CUSTOMER SUPPORT PERFORMANCE LOG")
    print("=" * 45)
    print("1. View records")
    print("2. Overall summary")
    print("3. Series operations")
    print("4. Query type report (saves a CSV file)")
    print("5. Problem cases")
    print("6. Graphs")
    print("0. Exit")
    choice = input("Enter your choice: ").strip()
    if choice == "0":
        print("Thank you. Goodbye!")
        break
    elif choice in options:
        options[choice]()
        if choice != "6":
            input("\nPress Enter to return to the menu...")
    else:
        print("Invalid choice. Enter a number from 0 to 6.")
