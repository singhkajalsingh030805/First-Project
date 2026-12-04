import csv

# Step 1: Create a sample orders.csv file so the program is fully runnable without extra setup
def create_sample_csv():
    data = [
        ["order_id", "warehouse", "item", "quantity", "unit_price", "status"],
        ["1001", "Chennai", "Steel bolts", "100", "12", "Shipped"],
        ["1002", "Pune", "Cable ties", "500", "2", "Shipped"],
        ["1003", "Chennai", "Safety gloves", "40", "85", "Pending"],
        ["1004", "Madurai", "Steel bolts", "60", "12", "Cancelled"],
        ["1005", "Pune", "Safety gloves", "25", "85", "Shipped"],
        ["1006", "Chennai", "Cable ties", "300", "2", "Shipped"],
        ["1007", "Madurai", "Safety gloves", "10", "85", "Pending"],
        ["1008", "Pune", "Steel bolts", "80", "12", "Shipped"],
        ["1009", "Chennai", "Cable ties", "200", "2", "Pending"]
    ]
    with open("orders.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(data)

# Step 2: Read orders.csv using csv.DictReader and calculate metrics grouped by dictionaries
def process_orders(filename="orders.csv"):
    shipped_revenue = {"Chennai": 0, "Madurai": 0, "Pune": 0}
    pending_counts = {"Chennai": 0, "Madurai": 0, "Pune": 0}
    cancelled_count = 0

    with open(filename, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            warehouse = row["warehouse"]
            status = row["status"]
            
            # Ensure unexpected warehouses are safely handled
            if warehouse not in shipped_revenue:
                shipped_revenue[warehouse] = 0
            if warehouse not in pending_counts:
                pending_counts[warehouse] = 0

            # Accumulate shipped revenue and count pending/cancelled orders
            if status == "Shipped":
                revenue = int(row["quantity"]) * int(row["unit_price"])
                shipped_revenue[warehouse] += revenue
            elif status == "Pending":
                pending_counts[warehouse] += 1
            elif status == "Cancelled":
                cancelled_count += 1

    return shipped_revenue, pending_counts, cancelled_count

# Step 3: Find the warehouse with the most pending orders
def find_most_pending(pending_counts):
    max_warehouse = None
    max_count = -1
    for warehouse in sorted(pending_counts.keys()):
        if pending_counts[warehouse] > max_count:
            max_count = pending_counts[warehouse]
            max_warehouse = warehouse
    return max_warehouse, max_count

# Step 4: Build the summary lines in alphabetical order by warehouse
def generate_summary_lines():
    create_sample_csv()
    shipped_revenue, pending_counts, cancelled_count = process_orders()
    
    lines = []
    lines.append("Shipped revenue by warehouse:")
    
    # Sort warehouses alphabetically
    sorted_warehouses = sorted(shipped_revenue.keys())
    for wh in sorted_warehouses:
        lines.append(f"{wh}: Rs {shipped_revenue[wh]}")
        
    lines.append(f"Orders cancelled: {cancelled_count}")
    
    max_wh, max_count = find_most_pending(pending_counts)
    lines.append(f"Warehouse with most pending orders: {max_wh} ({max_count})")
    
    total_revenue = sum(shipped_revenue.values())
    lines.append(f"Total shipped revenue: Rs {total_revenue}")
    
    return lines

# Step 5: Print the summary to the console and save it to summary.txt
def main():
    summary_lines = generate_summary_lines()
    
    # Print lines to the console
    for line in summary_lines:
        print(line)
        
    # Save the exact same lines to summary.txt
    with open("summary.txt", "w", encoding="utf-8") as file:
        for line in summary_lines:
            file.write(line + "\n")

if __name__ == "__main__":
    main()
