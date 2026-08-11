# Sales Data Analysis with Python

A Python-based sales data analysis project focused on data cleaning, exploratory analysis, KPI calculation, and business insights using a retail sales dataset.

## Project Overview

This project analyzes sales transactions to identify sales trends, top-performing categories, regional performance, product performance, and monthly sales patterns.

The analysis was performed using Python and Pandas, while Matplotlib was used to create visualizations.

## Dataset

The dataset contains 40 sales transactions with the following fields:

- OrderID
- OrderDate
- Category
- Product
- Region
- Quantity
- UnitPrice
- Sales

## Key Performance Indicators

The project calculates:

- Total Sales
- Total Orders
- Total Quantity Sold
- Average Order Value

## Analysis Performed

### Data Cleaning
- Checked for missing values
- Checked for duplicate records
- Converted order dates to datetime format
- Created a Month column for time-based analysis
- Checked dataset structure and data types

### Sales Analysis
- Sales by Category
- Sales by Region
- Monthly Sales Trend
- Sales by Product
- Quantity Sold by Product

### Business Insights

The analysis identifies:

- Highest-performing product category
- Highest-performing region
- Best-selling product by revenue
- Highest-sales month
- Product with the highest quantity sold

## Visualizations

The project includes the following visualizations:

- Monthly Sales Trend
- Sales by Category
- Sales by Region
- Sales by Product

All visualizations are stored in the `visualizations` folder.

## Technologies Used

- Python
- Pandas
- Matplotlib
- CSV
- Data Cleaning
- Exploratory Data Analysis (EDA)

## Project Structure

```text
Sales_Data_Analysis/
│
├── sales_data.csv
├── analysis.py
├── README.md
│
└── visualizations/
    ├── monthly_sales_trend.png
    ├── sales_by_category.png
    ├── sales_by_region.png
    └── sales_by_product.png
```

## How to Run

1. Clone or download the repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Install the required libraries:

```bash
pip install pandas matplotlib
```

5. Run the analysis:

```bash
python analysis.py
```

6. View the generated charts inside the `visualizations` folder.

## Skills Demonstrated

- Python Programming
- Pandas
- Data Cleaning
- Exploratory Data Analysis
- Data Visualization
- KPI Analysis
- Business Analysis
- Data Aggregation
- Problem Solving
- CSV Data Handling

## Future Improvements

- Add interactive dashboards using Power BI
- Use a larger real-world dataset
- Add automated reporting
- Add advanced statistical analysis
- Add interactive visualizations

## Project Purpose

This project was developed to strengthen practical data analysis skills by transforming raw sales data into meaningful business insights and visualizations using Python.