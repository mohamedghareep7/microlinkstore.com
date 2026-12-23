# Micro Link Store – Laptop Products Scraper

## Project Overview
This project is a web scraping and data analysis project focused on collecting laptop product information from the Micro Link Store website.

The project uses Selenium to extract product data across multiple pages, then uses Pandas to filter, analyze, and export the collected data into separate CSV files.

## Website
[Micro Link Store – Laptops](https://microlinkstore.com/collections/laptops)

## Technologies Used
- Python
- Selenium
- XPath
- Pandas
- CSV

## Data Collected
The scraper extracts the following information for each product:

- **Brand:** Product brand.
- **Description:** Product name and description.
- **Price:** Product price in EGP, converted to a numeric value.
- **Availability:** Product availability information.
- **Product Image:** Image URL.
- **Product Link:** Direct product URL.

## Pagination
The scraper navigates through 3 pages of laptop products to collect the available product information.

## Data Analysis and Filtering
Pandas is used to perform the following operations:

1. Filter products with prices above EGP 50,000.
2. Filter products priced between EGP 20,000 and EGP 50,000.
3. Extract the 5 most expensive products.
4. Extract the 5 cheapest products.
5. Filter products marked as "In stock".
6. Identify products with unavailable or missing availability information.
7. Search product descriptions for Lenovo, Dell, and HP.
8. Calculate the average price for each brand.
9. Count the number of products for each brand.
10. Check for duplicate records.
11. Check for missing values.

## Output Files
The project generates the following CSV files:

- `all products.csv`
- `query.csv`
- `betwean.csv`
- `top_5_highest_price.csv`
- `top_5_lowest_price.csv`
- `in_stock.csv`
- `out_of_stock.csv`
- `search_words.csv`
- `mean.csv`
- `items_count.csv`

Each analysis result is saved in a separate CSV file for easy access and further use.

## Key Skills Demonstrated
- Web scraping with Selenium.
- Browser automation and XPath element selection.
- Handling pagination.
- Extracting and cleaning product prices.
- Converting text prices into numeric values.
- Data filtering and grouping with Pandas.
- Identifying duplicate records and missing values.
- Exporting structured data and analysis results to CSV.

## Project Purpose
This project demonstrates practical web scraping and data analysis skills through a real e-commerce website, simulating common client requests for product data collection and analysis.
