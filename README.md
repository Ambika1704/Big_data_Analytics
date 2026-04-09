# Sales Analysis using Apache Spark


## Project Steps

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

This project walks through real-world dataset processing utilizing PySpark:

1. **Data Loading**: Initializes the Spark session and accesses the raw `train.csv` dataset into a DataFrame structure.
2. **Data Cleaning**: Drops unnecessary components like `Row ID` and `Postal Code`, and purges any duplicate data layers for streamlined performance.
3. **Handling Missing Values**: Normalizes empty segments by overwriting missing numeric properties with `0` and empty categorical properties with `"Unknown"`.
4. **Transformation**: Re-configures basic text date fields (`Order Date`, `Ship Date`) into computable Date formats via `to_date()`.
5. **Feature Engineering**: Segments the `Order Date` into `Year`, `Month`, and `Day`. Innovates a new column `shipping_days` mathematically mapped to the order transit period.
6. **Encoding**: Converts core textual data (Ship Mode, Region, etc.) into unique numbers via `StringIndexer`, then normalizes those figures via `OneHotEncoder`.
7. **Feature Assembly**: Gathers all encoded string traits alongside mathematical features and binds them mathematically using a `VectorAssembler`.
8. **Pipeline**: Constructs an end-to-end `Pipeline` mapping all previous encoding elements for simple unified transformation tasks.
9. **Final Output**: Demonstrates the polished `features` target, alongside verifying the fully transformed machine-learning-ready schema.


## How to Run the Project

1. Install PySpark and your relevant dependencies via Python (`pip install pyspark`).
2. Ensure that your dataset is located appropriately at `data/train.csv` relative to your operational folder.
3. To view basic PySpark operational methods, execute:
   ```bash
   python basic_commands.py
   ```
4. To run the full robust machine learning processing pipeline, execute:
   ```bash
   python sales_analysis.py
   ```
