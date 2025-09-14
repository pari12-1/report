# 🏥 Insurance Report Generator

A **Python tool** to analyze medical insurance data and generate a **professional PDF report** with summary statistics and visual charts.

---
## NOTE
- We Didn't add the chart_bmi.png , chart-regin.png , chart_smoker.png
and report.pdf . we only have the main code that is insurance_report.py 
and our insurance.csv file. 
- These images and report is generated when we run the program.
## 📊 Features

- **Quick Analysis**
  - Total records, average age, BMI
  - Average, highest, and lowest charges

- **Grouped Analysis**
  - Average charges by **smoker vs non-smoker**
  - Average charges by **region**

- **Visualizations**
  - Bar chart: Average charges by smoker status
  - Histogram: BMI distribution
  - Bar chart: Average charges by region

- **PDF Report**
  - Clean layout with headers
  - Embedded charts
  - Key statistics highlighted

---

## ⚡ Requirements

- Python 3.8+
- [pandas](https://pandas.pydata.org/)  
- [matplotlib](https://matplotlib.org/)  
- [fpdf2](https://pypi.org/project/fpdf2/)  

Install dependencies:

```bash 
pip install pandas matplotlib fpdf2
```
🚀 Usage

1. Clone the repository:

git clone https://github.com/yourusername/insurance-report-generator.git
cd insurance-report-generator

2. Place your CSV dataset in the project folder (replace insurance.csv).

Run the script:
```
python insurance_report.py
```
3. PDF report (insurance_report.pdf) will be generated automatically.

## 🖼 Sample Output

**Charts Generated:**  

![Average Charges by Smoker Status](report_generator/chart_smoker.png)  
![BMI Distribution](report_generator/chart_bmi.png)  
![Average Charges by Region](report_generator/chart_region.png)  
