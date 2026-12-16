# Data Cleaning Report
## Sales Dataset – 2023

### 1. Project Overview

This project involved cleaning and consolidating two sales datasets covering the first and second halves of 2023 (H1 and H2).

The objective was to produce a consistent, validated, and analysis-ready sales dataset by addressing duplicate records, invalid quantities, missing values, inconsistent text, date formats, and statistical outliers.

Additional product and customer information was used to recover missing values wherever possible.

### 2. Datasets Used

The following four CSV files were used:

| Dataset | Purpose |
|---|---|
| `sales_2023_H1.csv` | First-half sales records |
| `sales_2023_H2.csv` | Second-half sales records |
| `products.csv` | Product information and list prices |
| `customers.csv` | Customer information and regions |

### 3. Cleaning Procedures

#### A. Dataset Consolidation
- Loaded the H1 and H2 sales datasets.
- Standardized column names by removing surrounding whitespace and converting them to lowercase.
- Aligned the H2 column names with H1.
- Combined both datasets using `pd.concat()`.
- Removed duplicate records.

#### B. Invalid Quantity Handling
- Identified records with missing or non-positive quantities.
- Stored these records separately for review.
- Removed invalid quantity records from the main dataset.

#### C. Discount Standardization
- Replaced missing discount values with 0.
- Capped negative discounts at 0.
- Capped discounts above 90% at 90%.

#### D. Text Standardization
- Removed surrounding whitespace from region values.
- Converted region values to uppercase for consistency.

#### E. Product Data Integration
- Removed duplicate product records based on `product_id`.
- Used the product table's `list_price` to recover missing `unit_price` values.
- Identified records where unit prices remained missing.
- Stored these records in the invalid-data collection and excluded them from the cleaned dataset.

#### F. Customer Data Integration
- Removed duplicate customer records based on `customer_id`.
- Standardized customer region values.
- Recovered missing sales-region information using the customer table.
- Assigned `UNKNOWN` where region information remained unavailable.

#### G. Date Standardization
- Removed surrounding whitespace from date values.
- Parsed dates using three explicit formats:
  - `%Y-%m-%d`
  - `%d/%m/%Y`
  - `%b %d, %Y`
- Used `errors='coerce'` to identify dates that did not match the specified formats.
- Applied an assertion to ensure that every date was successfully parsed.
- Standardized the final date representation to `DD-MM-YYYY`.

#### H. Sales Calculation
- Converted quantity values to integers.
- Calculated sales using:

  `Sales = Quantity × Unit Price × (1 − Discount Percentage / 100)`

- Extracted the month from the standardized order date.

#### I. Outlier Detection
Statistical outlier detection was performed using Z-scores.

Three variables were examined:

1. Sales value across the dataset.
2. Quantity across the dataset.
3. Unit price within individual products.

Records exceeding an absolute Z-score of 3 in any of these checks were flagged as outliers.

These records were separated from the main dataset and added to the invalid-data collection.

### 4. Rejected Records Management

A separate dataset named `invalid_data.csv` was generated.

It contains records removed during cleaning, including:

- Missing or non-positive quantities.
- Records with unrecoverable missing unit prices.
- Records flagged as statistical outliers.

This provides a separate record of excluded observations rather than silently discarding them.

### 5. Final Output

The cleaning pipeline produces two CSV files:

| File | Description |
|---|---|
| `final_data.csv` | Cleaned dataset ready for exploratory data analysis |
| `invalid_data.csv` | Records excluded during the cleaning process |

The original input datasets were not overwritten.

### 6. Tools and Libraries

- Python
- Pandas
- NumPy
- Google Colab

### 7. Important Cleaning Assumptions and Limitations

- Missing discounts were treated as zero.
- Missing unit prices were recovered using product list prices where possible.
- Missing regions were recovered using customer information, with `UNKNOWN` used as a fallback.
- Discounts were restricted to the range of 0% to 90%.
- A Z-score threshold of 3 was used for outlier identification.
- Outlier detection identifies statistically unusual observations; it does not independently establish that a record is incorrect.
- Product-level price outlier detection was used to account for differences in normal prices between products.
- Records with dates that did not match the specified formats caused the pipeline to stop rather than being silently discarded.

### 8. Conclusion

The project established a reproducible Python-based data cleaning pipeline that consolidates multiple sales datasets, handles data-quality issues, recovers missing information where possible, standardizes records, and separates excluded observations for review.

The resulting cleaned dataset provides a foundation for further exploratory data analysis, including sales trends, regional performance, product analysis, customer behavior, and discount analysis.
