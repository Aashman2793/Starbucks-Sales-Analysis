# Starbucks North America Sales Analysis

**Did customers spending more per order make up for fewer transactions?** This independent case study compares eight quarters of North America segment data from Starbucks earnings reports for FY2023 and FY2024.

[Read the five-slide report](Review.pdf) · [Preview the workbook](Workbook_preview.pdf) · [Explore the data](Quarterly.csv)

![Quarterly sales dashboard showing sales, transaction growth, average ticket and operating margin](dashboard.png)

## Findings

- Comparable sales growth moved from +5% in Q1 FY2024 to −3% in Q2. Transaction growth fell from +1% to −7% while average ticket growth held at +4%.
- In Q4 FY2024, transactions fell 10% year over year and average ticket rose 4%. Starbucks reported a 6% decline in comparable sales and an 18.7% segment operating margin.
- Starting at 100 units of sales, lower order volume leaves 90. A 4% increase in ticket adds 3.6 units, offsetting **36% of the volume loss**. This calculation applies volume first and uses rounded inputs, which explains the small difference between the model and the reported rate.

## Explore the analysis

1. Choose **Code → Download ZIP** and extract the folder. Open **Start.html** in a browser. The dashboard runs locally without a server.
2. Select a quarter or click a row in the history table. Switch between five chart measures and adjust either slider to explore a scenario. **Restore quarter** returns both inputs to the selected period.
3. Open [Analysis.xlsx](Analysis.xlsx) to review the calculations and change the quarter in cell B6 on the Dashboard sheet. [Review.pptx](Review.pptx) contains the presentation and speaker notes.

To check the data, workbook formulas and report files, run the following from the extracted folder with Python 3.10 or later. No external packages are required.

```bash
python verify.py
```

## Sources and limits

[Quarterly.csv](Quarterly.csv) links each row to the corresponding Starbucks Investor Relations release. The FY2024 reports provide FY2023 comparison columns. Comparable sales measure eligible stores. Segment revenue includes additional activity such as new stores and licensed locations. Transaction counts do not identify individual customers.

The [report](Review.pdf) proposes a controlled trial of separate pickup queues. Public quarterly figures alone cannot establish the causes of lower demand. The trial is a proposal, and the slider results are hypothetical.

Independent analysis by Aashman Ajit Singh. No affiliation with Starbucks.
