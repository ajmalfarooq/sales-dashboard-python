import pandas as pd
import matplotlib.pyplot as plt
import os

# ----------------------------
# Create folder for saved charts
# ----------------------------
output_folder = "charts"
os.makedirs(output_folder, exist_ok=True)

# ----------------------------
# Read CSV file
# ----------------------------
df = pd.read_csv("sales_data.csv")

# ----------------------------
# Show data
# ----------------------------
print("=== Sales Data ===")
print(df)

# ----------------------------
# KPI Style Summary
# ----------------------------
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Orders"].sum()
average_sales = df["Sales"].mean()


best_sales_month=df.loc[df["Sales"].idxmax(),"Month"]
worst_sales_month=df.loc[df["Sales"].idxmin(),"Month"]
highest_order_month=df.loc[df["Orders"].idxmax(),"Month"]

df["Profit Margin %"] = (df["Profit"] / df["Sales"]) * 100
df["Sales Growth %"] = df["Sales"].pct_change() * 100

print("\n=== KPI SUMMARY ===")
print(f"Total Sales          : {total_sales}")
print(f"Total Profit         : {total_profit}")
print(f"Total Orders         : {total_orders}")
print(f"Average Sales        : {average_sales:.2f}")
print(f"Best sales Month     : {best_sales_month}")
print(f"Worst Sales Month    : {worst_sales_month}")
print(f"Highest Orders Month : {highest_order_month}")
df["Sales Growth %"] = df["Sales"].pct_change() * 100
df["Profit Margin %"] = ((df["Profit"] / df["Sales"]) * 100).round(2)
df["Sales Growth %"] = (df["Sales"].pct_change() * 100).fillna(0).round(2)
print("\n=== EXTRA ANALYSIS ===")
print(df[["Month", "Profit Margin %", "Sales Growth %"]])

print("\n=== FINAL INSIGHTS ===")
print(f"The highest sales were recorded in {best_sales_month}.")
print(f"The lowest sales were recorded in {worst_sales_month}.")
print(f"The highest number of orders was recorded in {highest_order_month}.")
print("Overall, the business showed fluctuating sales growth across the months.")
print("Profit margins remained fairly consistent, staying close to the 25%–30% range.")

# ----------------------------
# Chart 1: Bar Chart for Sales
# ----------------------------
plt.figure(figsize=(8, 5))
plt.bar(df["Month"], df["Sales"], color="skyblue")
plt.title("Monthly Sales Performance", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(axis="y",linestyle="--",alpha=0.7)
plt.tight_layout()
plt.savefig(f"{output_folder}/monthly_sales_bar.png")
plt.show()
plt.close()

# ----------------------------
# Chart 2: Line Chart for Profit
# ----------------------------
plt.figure(figsize=(8, 5))
plt.plot(df["Month"], df["Profit"], marker="o", color="green", linewidth=2)
plt.title("Monthly Profit Trend", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Profit Amount")
plt.grid(True,linestyle="--",alpha=0.7)
plt.tight_layout()
plt.savefig(f"{output_folder}/monthly_profit_line.png")
plt.show()
plt.close()

# ----------------------------
# Chart 3: Pie Chart for Orders
# ----------------------------
plt.figure(figsize=(7, 7))
plt.pie(df["Orders"],labels=df["Month"],autopct="%1.1f%%",startangle=90)
plt.title("Sales share by Month", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig(f"{output_folder}/orders_pie_chart.png")
plt.show()
plt.close()

# ----------------------------
# Chart 4: Histogram for Sales
# ----------------------------
plt.figure(figsize=(8, 5))
plt.hist(df["Sales"], bins=5, color="orange", edgecolor="black")
plt.title("Sales Distribution ", fontsize=14, fontweight="bold")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.grid(axis="y",linestyle="--",alpha=0.7)
plt.tight_layout()
plt.savefig(f"{output_folder}/sales_histogram.png")
plt.show()
plt.close()

print(f"\nAll charts have been saved in the '{output_folder}' folder.")

# ----------------------------
# Save report to text file
# ----------------------------
with open("sales_report.txt", "w") as file:
    file.write("=== SALES SUMMARY REPORT ===\n\n")
    file.write("=== KPI SUMMARY ===\n")
    file.write(f"Total Sales          : {total_sales}\n")
    file.write(f"Total Profit         : {total_profit}\n")
    file.write(f"Total Orders         : {total_orders}\n")
    file.write(f"Average Sales        : {average_sales:.2f}\n")
    file.write(f"Best Sales Month     : {best_sales_month}\n")
    file.write(f"Worst Sales Month    : {worst_sales_month}\n")
    file.write(f"Highest Orders Month : {highest_order_month}\n\n")

    file.write("=== EXTRA ANALYSIS ===\n")
    for index, row in df.iterrows():
        file.write(
            f"{row['Month']} -> Profit Margin: {row['Profit Margin %']}%, "
            f"Sales Growth: {row['Sales Growth %']}%\n"
        )

    file.write("\n=== FINAL INSIGHTS ===\n")
    file.write(f"The highest sales were recorded in {best_sales_month}.\n")
    file.write(f"The lowest sales were recorded in {worst_sales_month}.\n")
    file.write(f"The highest number of orders was recorded in {highest_order_month}.\n")
    file.write("Overall, the business showed fluctuating sales growth across the months.\n")
    file.write("Profit margins remained fairly consistent, staying close to the 25%–30% range.\n")
print("\nAll charts have been saved in the 'charts' folder.")
print("Sales report has been saved as 'sales_report.txt'.")