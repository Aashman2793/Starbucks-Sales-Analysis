STARBUCKS NORTH AMERICA SALES ANALYSIS
Aashman Ajit Singh | Independent case study | FY2023 and FY2024

RUN ON WINDOWS 11
1. Right-click Starbucks_Project.zip, select Extract All and select Extract.
2. Open the extracted Starbucks folder. Double-click Start.html. If Windows asks
   for a program, choose Microsoft Edge. No setup, web server or account is needed.
3. The initial view shows FY24 Q4. Look for -6% comparable sales, -10% orders,
   +4% average ticket and 18.7% operating margin. All calculations run locally.
4. Use Focus quarter or a period in the table to change the selection. Use the
   chart menu to compare sales drivers, revenue, operating income, margin or stores.
   On a phone or small window, scroll the table horizontally.
5. Drag the sliders to try a different order or ticket growth rate. Restore
   quarter resets both. Selecting another period resets them too. The simulator
   is hypothetical. The table, exports and Excel source values stay historical.
6. Export analysis CSV saves all eight periods with calculated fields to your
   browser's download folder. Print report opens the print dialog. Select Save
   as PDF if you need a copy of the current view. Report links require internet.
7. Close the browser tab to exit. Double-click Start.html to run again.

EXCEL AND PRESENTATION
Open Analysis.xlsx directly in Excel. Dashboard cell B6 has a quarter dropdown.
The KPI row and highlighted history row update, while the chart shows all eight
quarters. Analysis contains the calculations and yearly comparison. Sources
contains the North America table values and hyperlinks. Confirm all checks say
OK. A missing value must be restored before using results. If results do not
refresh after a change, check Formulas > Calculation Options > Automatic.
Open Review.pptx in PowerPoint. Press F5 to present, Esc to exit. Use the notes
pane for presenter cues. Review.pdf contains the same slides for browser use.
The standalone web app and PDF work without Office. If a browser downloads an
Office file instead of opening it, use the original in the extracted folder.
Keep the files together. Extract a fresh copy if a file is moved or overwritten.

SCOPE AND REPRODUCTION
Quarterly.csv holds the verified historical snapshot. Percent fields use
percentage units, so -6 means -6%. The workbook uses Excel percentage cells.
The dashboard embeds the same rows in Start.html so it works offline even
when browsers block local file requests. Its HTML, CSS and JavaScript are the
complete app source. There is no backend, telemetry or live data feed. Editing
one file will not change the other reports. This is a fixed historical case.
Optional local audit with Python 3.10 or later: open the extracted folder in
File Explorer, type cmd in the address bar, press Enter and run
    python verify.py
No pip installs needed. This checks the delivered snapshot, not personal edits.

HOW TO EXPLAIN THE PROJECT
Question: Did higher spending per order offset the drop in transaction volume?
The FY24 North America segment tables include FY23 comparison columns.
Each quarterly growth rate uses the corresponding prior-year quarter.
Average ticket means spend per transaction. Order counts cannot tell us the
number of individual customers. Comparable store rates have a narrower scope
than segment revenue. The latter includes new stores and licensed activity.

Q4 walkthrough: set prior sales to 100. Holding ticket fixed, losing 10% of
orders leaves 90. Spending 4% more per order adds 3.6 points to reach 93.6.
The estimated recovery is 3.6 divided by 10, or 36%. The result depends on
applying volume first. It is not a 36% increase in revenue. The estimated
sales change is -6.4%, while Starbucks published -6%. The source percentages
are rounded. Use the published values in the historical chart. At 90% of
prior volume, ticket growth of 1/0.90 - 1, or 11.11%, would keep sales flat.

Financial comparison: sum four quarterly amounts for each year, then divide
annual operating income by annual revenue for the margin. Subtract the two
unrounded margins to get a decline of about 0.86 percentage points.
A possible follow-up is the pickup queue experiment on slide 5. For each
metric compare (pilot after - pilot before) with (control after - control
before). Evaluate uncertainty before expanding. Store-level data are not
available here. No experiment was run and no causal effect is claimed.
