# Sales Data Analysis System

## Project Overview
This repository contains a professional-grade Python tool designed to transform raw sales data into actionable business intelligence. Unlike basic scripts that only aggregate totals, this system analyzes the relationship between sales volume and revenue generation while monitoring data distribution for potential outliers.

## Key Features
* **Dual-Metric Ranking:** Identifies the "Best Seller" by both Total Revenue (Financial Impact) and Sales Volume (Popularity).
* **Statistical Integrity:** Calculates both Mean and Median sale values to identify data skewness.
* **Automated Data Cleaning:** Implements a transparent cleaning pipeline that handles missing values without compromising dataset validity.
* **Error Handling:** Robust protection against file absence and malformed CSV headers.

## Technical Stack
* **Language:** Python 3.x
* **Primary Library:** [Pandas](https://pandas.pydata.org/)
* **Architecture:** Modular functional programming with comprehensive error trapping.

## Repository Structure
* `sales_analysis.py`: The core processing engine.
* `sales_data.csv`: The raw input dataset (100 rows).
* `analysis_report.md`: A formatted executive summary of the findings.
* `requirements.txt`: Environment dependencies.
* `screenshots/`: Visual proof of successful execution and error handling.

## How to Use
1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
2.  **Run the Analysis:**
    ```bash
    python sales_analysis.py
    ```
3.  **Review Results:**
    The terminal will output a formatted report, and specific insights can be documented in the `analysis_report.md` file.

## Sample Output
The system generates a clean terminal interface:
```text
========================================
PROFESSIONAL SALES ANALYSIS
========================================
Total Revenue:           ₹12,365,048.00
Total Units Sold:        1,250 units
----------------------------------------
Average Sale Value:      ₹123,650.48
Median Sale Value:       ₹85,000.00
----------------------------------------
Top Product (Revenue):   Laptop
Top Product (Volume):    Wireless Mouse
========================================