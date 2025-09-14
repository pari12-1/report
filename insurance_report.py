import pandas as pd
import matplotlib.pyplot as plt
from fpdf import FPDF, XPos, YPos

# 1. Load dataset

df = pd.read_csv("insurance.csv")  # Replace with your CSV file path

# 2. Quick analysis

total_records = len(df)
avg_age = df["age"].mean()
avg_bmi = df["bmi"].mean()
avg_charges = df["charges"].mean()
highest_charge = df["charges"].max()
lowest_charge = df["charges"].min()

# Smoker vs non-smoker average charges
smoker_charges = df.groupby("smoker")["charges"].mean()


# 3. Generate charts

# Chart 1: Average charges by smoker status
df.groupby("smoker")["charges"].mean().plot(kind="bar", color=["green", "red"])
plt.title("Average Charges by Smoker Status")
plt.ylabel("Average Charges ($)")
plt.savefig("chart_smoker.png")
plt.close()

# Chart 2: BMI distribution
df["bmi"].plot(kind="hist", bins=20, color="skyblue", edgecolor="black")
plt.title("BMI Distribution")
plt.xlabel("BMI")
plt.savefig("chart_bmi.png")
plt.close()

# Chart 3: Average charges by region
df.groupby("region")["charges"].mean().plot(kind="bar", color="orange")
plt.title("Average Charges by Region")
plt.ylabel("Average Charges ($)")
plt.savefig("chart_region.png")
plt.close()


# 4. Generate PDF report

pdf = FPDF()
pdf.add_page()

# Title
pdf.set_font("Helvetica", "B", 18)
pdf.cell(200, 10, "Medical Insurance Cost Analysis", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
pdf.ln(5)
pdf.set_draw_color(0, 0, 0)
pdf.line(10, pdf.get_y(), 200, pdf.get_y())
pdf.ln(10)

# Summary Section
pdf.set_font("Helvetica", "B", 14)
pdf.cell(200, 10, "Summary", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_font("Helvetica", size=12)
pdf.ln(5)
pdf.cell(200, 8, f"Total Records: {total_records}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.cell(200, 8, f"Average Age: {avg_age:.1f}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.cell(200, 8, f"Average BMI: {avg_bmi:.1f}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.cell(200, 8, f"Average Charges: ${avg_charges:,.2f}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.cell(200, 8, f"Highest Charge: ${highest_charge:,.2f}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.cell(200, 8, f"Lowest Charge: ${lowest_charge:,.2f}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.ln(10)

# Smoker Analysis
pdf.set_font("Helvetica", "B", 14)
pdf.cell(200, 10, "Average Charges by Smoker Status", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_font("Helvetica", size=12)
pdf.ln(2)
for smoker, charge in smoker_charges.items():
    pdf.cell(200, 8, f"{smoker.capitalize()}: ${charge:,.2f}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.ln(10)

# Charts Section
pdf.set_font("Helvetica", "B", 14)
pdf.cell(200, 10, "Visualizations", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.ln(5)

pdf.set_font("Helvetica", "I", 12)
pdf.cell(200, 8, "Average Charges by Smoker Status", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.image("chart_smoker.png", x=30, w=150)
pdf.ln(10)

pdf.cell(200, 8, "BMI Distribution", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.image("chart_bmi.png", x=30, w=150)
pdf.ln(10)

pdf.add_page()  # Start new page for next chart
pdf.cell(200, 8, "Average Charges by Region", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.image("chart_region.png", x=30, w=150)

# Save PDF
pdf.output("report.pdf")
print("your report is created")
