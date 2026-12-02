# Big Sky Bites — Food Truck Management Application

## Business Problem
Big Sky Bites is a food truck that needs a simple way to manage food inventory, update prices and quantities, and track customer purchases. This application helps organize inventory and sales information in one place while reducing the need for manual recordkeeping.

## Business Question
How can Big Sky Bites track its available inventory and maintain accurate records of customer sales?

## How to Run

Install Python 3 and Git before running the app.

1. Clone the repository and open its folder in a terminal.

   ```bash
   git clone https://github.com/DemingA55/biz-app_food-truck.git
   cd biz-app_food-truck
   ```

2. Install Matplotlib.

   ```bash
   python -m pip install matplotlib
   ```

3. Start the app.

   ```bash
   python main.py
   ```

   If your computer uses `python3`, use it in both Python commands above.

4. Enter a number from 1 to 7 to choose a menu option. Choose **7. Save and Exit** to save changes to the CSV files and close the app.

## Menu Options
1. **View Menu and Inventory** — Displays available food items, prices, and quantities.
2. **Update Inventory** — Allows the user to add new food items or change existing prices and quantities.
3. **Record a Sale** — Records the item, quantity, and sale date, calculates the total, and reduces inventory.
4. **View Sales Report** — Displays sales totals, revenue, average transaction value, and best-selling items.
5. **Run Sales Simulation** — Compares three daily prep plans, recommends one, and saves a chart.
6. **Generate Charts** — Shows units sold by menu item and total revenue by day.
7. **Save and Exit** — Saves inventory and sales transactions to their CSV files and closes the application.

## Files

- `main.py` — Runs the main menu and connects the application's functions.
- `big_sky_bites.py` — Manages inventory, records sales, and handles CSV file storage.
- `reports.py` — Generates sales reports and charts.
- `inventory.csv` — Stores food item names, prices, and available quantities.
- `sales.csv` — Stores the item, quantity, unit price, total, and date for each sale.
- `units_sold_by_item.png` — Bar chart showing how many units of each menu item were sold.
- `simulation.py` — Simulates daily demand and compares food prep plans.
- `simulation_results.png` — Shows the average daily leftovers for each prep plan.
- `revenue_by_day.png` — Line chart showing total revenue for each sale date.


## Charts

### Units Sold by Menu Item

![Units Sold by Menu Item](units_sold_by_item.png)

This bar chart compares the number of units sold for each menu item, helping Big Sky Bites identify its most popular products.

### Revenue by Day

![Revenue by Day](revenue_by_day.png)

This line chart adds up sales by date so Big Sky Bites can compare daily revenue. December 1 was the highest-revenue day in the demo data at $156.00.

## Simulation

How much food should Big Sky Bites prepare each day to meet customer demand while minimizing leftovers?

The program randomly generates daily demand for each menu item. It simulates 1,000 days for each of three prep plans: Light, Standard, and Heavy. It measures average leftovers and average missed units per day.

![Average daily leftovers by prep plan](simulation_results.png)

**Recommendation.** Use the Standard prep plan. Light leaves the least food but exceeds the target of five missed units per day. Standard meets the target and leaves less food than Heavy.

**Assumption.** Each menu item uses the same demand range every day. Actual demand may vary on weekends or during events.



## Author
Asher Deming