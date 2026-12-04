# Warehouse Shipment Summary

## What this page does
This web page runs Ravi's Python order summary script (`shipment_summary.py`) directly in your web browser without needing Python installed on your computer. It reads `orders.csv`, calculates shipped revenue by warehouse, counts cancelled and pending orders, displays the output, and lets you download `summary.txt`.

## How to open it
1. Visit your published GitHub Pages URL (or open the project through a local web server).
2. Wait a few seconds for Python to finish loading in the browser.
3. Click **Run the summary** to execute the script.
4. Click **Download summary.txt** to save the generated report.

## How to change the data in orders.csv
1. Open `orders.csv` in any text editor or spreadsheet program (or edit it directly on GitHub).
2. Keep the first header row (`order_id,warehouse,item,quantity,unit_price,status`) unchanged.
3. Add, edit, or remove order rows below the header using `Shipped`, `Pending`, or `Cancelled` for the `status` column.
4. Save the file and reload the web page to run the summary with your updated data.
