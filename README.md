# Data Visualization and Storytelling (Task 2)

**Elevate Labs — Data Analyst Internship**

## Project Objective
Create clear, business-focused data visualizations and a storytelling report that uncover revenue drivers, regional performance gaps, and discounting impacts on profitability.

## Repository Contents
- `Superstore_Sales_Data.csv` — Retail sales dataset (800 orders across Regions, Categories, Sub-Categories, and Discount tiers)
- `generate_visuals.py` — Python script for KPI aggregation and visual analysis
- `Task2_Visual_Storytelling_Report.pdf` — Executive visual storytelling report with KPI cards, 4 annotated charts, and business recommendations
- `visuals/` — High-resolution PNG charts ready for Tableau/Power BI or GitHub presentation:
  - `01_sales_profit_trend.png`
  - `02_subcategory_profitability.png`
  - `03_regional_performance.png`
  - `04_discount_impact.png`

## Key Business Insights
1. **Profit Concentration:** Technology and core Office Supplies (Copiers, Phones, Paper) generate the majority of net profit, while **Tables** underperform due to thin base margins and heavy discounting.
2. **Discount Threshold:** Orders with **0%–20% discounts** remain profitable on average, whereas discounts of **30% or higher** consistently turn average order profit negative.
3. **Regional Variance:** **West** and **East** convert sales into profit efficiently, while **Central** experiences margin compression driven by higher discount frequency.

## How to Use with Tableau / Power BI
1. Open **Tableau Desktop / Tableau Public** (or Power BI).
2. Connect to `Superstore_Sales_Data.csv`.
3. Recreate or extend the 4 core views (`Sales & Profit Trend`, `Sub-Category Profit`, `Regional Comparison`, and `Discount vs. Profit`) into an interactive Dashboard/Story and export screenshots if desired.

## Interview Questions & Answers

1. **What is the importance of data visualization?**  
   Data visualization translates complex tabular datasets into clear visual patterns, trends, and outliers, enabling faster and more accurate business decisions.

2. **When do you use a pie chart vs bar chart?**  
   Use a **bar chart** when comparing values across categories accurately (especially with more than 3–4 categories or close values). Use a **pie chart** only to show simple part-to-whole shares with a few distinct categories totaling 100%.

3. **How do you make visualizations more engaging?**  
   Anchor every chart to a specific business question, use insight-driven titles, keep layouts uncluttered, highlight key anomalies with purposeful color, and include concise takeaways.

4. **What is data storytelling?**  
   Data storytelling combines data analysis, visual design, and a structured narrative (context, key findings, and actionable recommendations) to guide stakeholders toward a decision.

5. **How do you avoid misleading visualizations?**  
   Start bar chart axes at zero, maintain consistent scales, avoid cherry-picking time periods, label units clearly, and show rates/margins alongside raw totals.

6. **What are best practices in dashboard design?**  
   Place top KPIs at the top, avoid clutter and excessive colors, group related visuals logically, provide clean interactive filters, and give every chart a clear purpose.

7. **What tools have you used for visualization?**  
   Tableau, Microsoft Excel, and Python visualization libraries (Matplotlib / Seaborn).
