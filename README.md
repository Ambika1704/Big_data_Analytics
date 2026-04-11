# Sales Data Analysis using Apache Spark

## Project Steps

### Project Overview

This project demonstrates an end-to-end sales data analytics workflow using Apache Spark on the `train.csv` dataset. The objective is to transform raw transactional sales records into a clean, analysis-ready dataset that supports business insight generation, trend evaluation, and downstream machine learning workflows.

Sales data analysis plays a critical role in understanding revenue drivers, customer behavior, product demand, and regional performance. By processing the data through a scalable Spark-based pipeline, this project shows how analytical engineering practices can be applied to convert operational data into actionable business intelligence.

### Objectives

- Build a reliable data processing pipeline for large-scale sales data analysis.
- Clean and standardize raw transactional data for consistent analytical use.
- Prepare business-relevant features that support trend analysis and performance evaluation.
- Identify meaningful patterns across categories, segments, shipping modes, and regions.
- Enable data-driven decision-making by creating a structured foundation for reporting and machine learning.

### Dataset Description

The project uses the `data/train.csv` dataset, which contains retail sales transaction records. Each row represents an individual sales entry and includes order-level, customer-level, product-level, and geographic attributes.

Key data elements include:

- Order information such as `Order ID`, `Order Date`, and `Ship Date`
- Customer attributes such as `Customer ID`, `Customer Name`, and `Segment`
- Geographic fields such as `Country`, `City`, `State`, and `Region`
- Product attributes such as `Category`, `Sub-Category`, and `Product Name`
- Target business metric: `Sales`

The dataset combines categorical, numerical, and date-based fields, making it suitable for descriptive analytics, pattern discovery, feature engineering, and machine learning preparation.

### Data Processing Pipeline Architecture

```mermaid
graph TD
    A[(Raw Data: train.csv)] -->|spark.read.csv| B(1. Data Loading)
    B -->|drop & dropDuplicates| C(2. Data Cleaning)
    C -->|fillna| D(3. Handle Missing Values)
    D -->|to_date| E(4. Transformation)
    E -->|year, month, datediff| F(5. Feature Engineering)
    
    F --> G{Apache Spark ML Pipeline}
    
    subgraph MLlib Pipeline Sequence
        direction TB
        G1(String Indexer) --> G2(One Hot Encoder)
        G2 --> G3(Vector Assembler)
    end
    
    G --> G1
    G3 -->|model.transform| H[(Final Features DataFrame)]
```

### Project Workflow / Pipeline

The workflow begins with loading raw sales records into a Spark DataFrame, followed by data cleaning, missing value treatment, date conversion, and feature engineering. The processed dataset is then passed through a Spark ML pipeline to encode categorical variables and assemble model-ready feature vectors for analytical and predictive use cases.

### Key Features

- End-to-end sales data preprocessing using PySpark
- Automated handling of missing values and duplicate records
- Date transformation for time-based analysis
- Feature engineering for shipping and order behavior
- Categorical encoding using Spark MLlib components
- Final feature vector generation for scalable analytics and machine learning

### Data Preprocessing

The preprocessing stage is designed to improve data quality and analytical reliability. The pipeline performs the following steps:

- Removes non-essential columns such as `Row ID` and `Postal Code`
- Eliminates duplicate records to maintain dataset consistency
- Handles missing values by filling numerical fields with `0` and categorical fields with `Unknown`
- Converts `Order Date` and `Ship Date` into proper date formats
- Casts the `Sales` column into a numeric type suitable for analysis

These steps ensure that the dataset is structured, standardized, and ready for robust downstream processing.

### Feature Engineering

To support business analysis and machine learning preparation, the project derives additional attributes from the order lifecycle:

- `Year`, `Month`, and `Day` extracted from `Order Date`
- `shipping_days` calculated as the difference between `Ship Date` and `Order Date`

These engineered features help capture seasonal patterns, transaction timing, and operational shipping performance.

### Technologies Used

- `Apache Spark`: Core distributed processing engine used for scalable data transformation and analysis
- `PySpark`: Python interface for Spark used to build the data pipeline
- `Spark MLlib`: Used for `StringIndexer`, `OneHotEncoder`, `VectorAssembler`, and pipeline creation
- `Python`: Primary programming language for orchestration and data processing logic

### Analysis Performed

This project supports multiple forms of analytics on the sales dataset:

- Descriptive analysis to summarize sales records and dataset structure
- Category-level sales aggregation to evaluate product performance
- Trend-oriented analysis through date-based feature extraction
- Pattern discovery across customer segments, regions, shipping modes, and product groups
- Feature preparation for future predictive modeling workflows

### Results / Insights

The pipeline creates a structured analytical dataset that can be used to identify:

- Sales contribution by major product categories and sub-categories
- Regional and segment-based performance differences
- Order and shipping patterns over time
- Operational indicators such as delivery duration through `shipping_days`
- High-performing product groups and areas that may require further business attention

While the current implementation focuses on data preparation and foundational aggregation, it establishes a strong base for deeper dashboarding, forecasting, and decision-support analysis.

This project walks through a real-world sales dataset processing workflow using PySpark:

1. **Data Loading**: Initializes a Spark session and loads `train.csv` into a DataFrame with inferred schema and header support.
2. **Data Cleaning**: Removes unnecessary columns and duplicate records to improve data quality and reduce noise.
3. **Handling Missing Values**: Replaces missing numerical values with `0` and categorical values with `Unknown` to preserve processing continuity.
4. **Transformation**: Converts raw date strings into Spark date types for time-based analysis.
5. **Feature Engineering**: Extracts `Year`, `Month`, and `Day` from order dates and creates `shipping_days` to measure fulfillment duration.
6. **Encoding**: Transforms key categorical fields such as `Ship Mode`, `Segment`, `Region`, `Category`, and `Sub-Category` using `StringIndexer` and `OneHotEncoder`.
7. **Feature Assembly**: Combines encoded categorical variables and engineered numerical fields into a single `features` vector.
8. **Pipeline**: Builds a reusable Spark ML pipeline for consistent end-to-end transformation.
9. **Final Output**: Produces a machine-learning-ready DataFrame containing engineered features and the `Sales` target variable.

### Conclusion

This project presents a practical sales analytics pipeline that reflects real-world data engineering and analytical preparation practices. By combining data cleaning, transformation, feature engineering, and scalable Spark ML processing, it creates a reliable foundation for business reporting, trend analysis, and advanced predictive modeling.

## How to Run the Project

1. Install the required dependency:
   ```bash
   pip install -r requirements.txt
   ```
2. Ensure the dataset is available at `data/train.csv`.
3. To review basic PySpark operations, run:
   ```bash
   python basic_commands.py
   ```
4. To execute the full sales analytics pipeline, run:
   ```bash
   python sales_analysis.py
   ```
