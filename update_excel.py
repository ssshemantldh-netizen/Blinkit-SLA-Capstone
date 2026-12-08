
import csv
import os
import shutil
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

workbook_file = "Blinkit_SLA_Analysis.xlsx"
backup_file = "Blinkit_SLA_Analysis_Backup.xlsx"

# Protect the original workbook
if not os.path.exists(backup_file):
    shutil.copy2(workbook_file, backup_file)

# Read KPI data
with open("kpi_summary.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    kpi = next(reader)

# Open existing workbook
wb = load_workbook(workbook_file)

# Replace KPI sheet if it already exists
if "KPI Summary" in wb.sheetnames:
    del wb["KPI Summary"]

ws = wb.create_sheet("KPI Summary", 0)

# Dashboard title
ws.merge_cells("A1:D1")
ws["A1"] = "BLINKIT SLA PERFORMANCE DASHBOARD"
ws["A1"].font = Font(size=16, bold=True, color="FFFFFF")
ws["A1"].fill = PatternFill("solid", fgColor="1F4E78")
ws["A1"].alignment = Alignment(horizontal="center")

# KPI headings and values
metrics = [
    ("Overall SLA Compliance", float(kpi["overall_compliance_pct"]) / 100),
    ("First 7 Days Compliance", float(kpi["first_7_days_pct"]) / 100),
    ("Last 7 Days Compliance", float(kpi["last_7_days_pct"]) / 100),
]

ws["A3"] = "Performance Metric"
ws["B3"] = "Value"

for cell in ws[3][:2]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="4472C4")

for row_num, (name, value) in enumerate(metrics, start=4):
    ws.cell(row_num, 1, name)
    ws.cell(row_num, 2, value)
    ws.cell(row_num, 2).number_format = "0.00%"

# Formatting
for row in ws.iter_rows(min_row=3, max_row=6, min_col=1, max_col=2):
    for cell in row:
        cell.alignment = Alignment(horizontal="center")

ws.column_dimensions["A"].width = 32
ws.column_dimensions["B"].width = 20
ws.freeze_panes = "A3"



from openpyxl.chart import BarChart, Reference

# Create SLA compliance comparison chart
chart = BarChart()
chart.type = "col"
chart.style = 10
chart.title = "SLA Compliance: First 7 Days vs Last 7 Days"
chart.y_axis.title = "Compliance (%)"
chart.x_axis.title = "Period"
chart.y_axis.scaling.min = 0
chart.y_axis.scaling.max = 1
chart.y_axis.numFmt = "0%"

data = Reference(ws, min_col=2, min_row=5, max_row=6)
categories = Reference(ws, min_col=1, min_row=5, max_row=6)

chart.add_data(data, titles_from_data=False)
chart.set_categories(categories)
chart.height = 8
chart.width = 15

ws.add_chart(chart, "D3")

# Executive Business Insights
ws["A9"] = "EXECUTIVE BUSINESS INSIGHTS"
ws["A9"].font = Font(size=14, bold=True, color="FFFFFF")
ws["A9"].fill = PatternFill("solid", fgColor="1F4E78")
ws.merge_cells("A9:D9")

insights = [
    "Overall SLA compliance stands at 79.01%.",
    "First 7 days compliance was 80.97%.",
    "Last 7 days compliance declined to 76.14%.",
    "Compliance declined by 4.83 percentage points.",
    "Investigate Whitefield-Lunch and Andheri-Evening performance.",
    "Prioritise operational improvements in low-compliance cells."
]

for row_num, insight in enumerate(insights, start=10):
    ws.cell(row_num, 1, insight)
    ws.merge_cells(start_row=row_num, start_column=1,
                   end_row=row_num, end_column=4)
    ws.cell(row_num, 1).alignment = Alignment(wrap_text=True)

ws.column_dimensions["A"].width = 38
ws.column_dimensions["B"].width = 20
ws.column_dimensions["C"].width = 18
ws.column_dimensions["D"].width = 18


print("KPI Summary sheet added successfully!")
print("Existing sheets preserved:", wb.sheetnames)
print("Existing sheets preserved:", wb.sheetnames)
# Save workbook after adding chart
wb.save(workbook_file)

print("KPI Summary and chart saved successfully!")
