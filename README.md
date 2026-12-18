# 📊 Modern Data Stack & Specializations Quiz

Test your practical knowledge across **Data Engineering**, **Analytics Engineering**, **Data Science**, **Business Intelligence**, **SQL**, **dbt**, **Power BI / DAX**, and **Python**.

> **Try it in your browser:** open [`index.html`](index.html). To play in your terminal, run `python quiz.py`.

The repository includes this collapsible-answer Markdown quiz, a browser-based quiz with topic filters, and a zero-dependency Python CLI. The questions in `quiz.py` are the source of truth for this README and the browser quiz.

To regenerate the README and browser questions after editing the CLI quiz, run `python sync_quiz.py`.

---

## 🛠️ Data Engineering

### 1. What is a primary advantage of the ELT pattern over traditional ETL in cloud warehouses?
- **A)** Minimizes raw data storage costs by filtering everything before landing.
- **B)** Completely eliminates the need for schema definitions.
- **C)** Leverages elastic cloud warehouse compute to transform data after loading.
- **D)** Ensures real-time streaming with zero pipeline lag.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **C**<br>
*Explanation:* ELT pushes heavy transformations into scalable cloud warehouses (Snowflake, BigQuery, Databricks).
</details>

### 2. In stream processing (Flink, Kafka Streams), what does a 'tumbling window' do?
- **A)** Groups events into contiguous, non-overlapping time intervals.
- **B)** Creates overlapping intervals that slide forward continuously.
- **C)** Triggers computations only when the stream goes idle.
- **D)** Retains data indefinitely in a compact topic log.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **A**<br>
*Explanation:* Tumbling windows slice streams into fixed-size, non-overlapping chunks (e.g., every 5 minutes).
</details>

### 3. In a columnar cloud warehouse, what is the primary benefit of partitioning a table by date?
- **A)** Allows query engines to skip scanning irrelevant data blocks (partition pruning).
- **B)** Automatically encrypts data at rest using AES-256.
- **C)** Maintains a B-tree index on every text column.
- **D)** Converts strings into integer hashes to save RAM.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **A**<br>
*Explanation:* Partition pruning lets the engine ignore storage blocks outside your date filter, saving cost and time.
</details>


---

## 🏗️ Analytics Engineering

### 4. In a star schema design, what typically characterizes a Dimension table?
- **A)** Contains high-volume transactional measurements and foreign keys.
- **B)** Heavily normalized into 3NF/BCNF to save storage.
- **C)** Contains only pre-computed daily summary numbers.
- **D)** Stores descriptive attributes (customer, region) and a primary key to slice facts.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **D**<br>
*Explanation:* Dimensions provide the descriptive 'who, what, where, when' context for numeric fact tables.
</details>

### 5. In dbt, which materialization strategy processes only new/updated records since the last run?
- **A)** view
- **B)** incremental
- **C)** table
- **D)** ephemeral

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **B**<br>
*Explanation:* Incremental models insert or update only new records, avoiding full table rebuilds.
</details>

### 6. What are generic data assertions (like `not_null` and `unique` in dbt) designed to catch?
- **A)** Syntax errors in the warehouse compiler.
- **B)** Slow execution times of window functions.
- **C)** Cloud storage billing spikes.
- **D)** Violations of business logic and data integrity before downstream BI usage.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **D**<br>
*Explanation:* Assertions act as unit tests for your data tables before stakeholders query them.
</details>


---

## 🤖 Data Science & Machine Learning

### 7. Why should you split your data first, then fit a scaler (e.g., StandardScaler) exclusively on the training set?
- **A)** Prevents data leakage from test set statistics into the training process.
- **B)** Reduces NumPy array memory footprint.
- **C)** Forces the test set to have a mean of zero.
- **D)** Required by scikit-learn to avoid syntax errors.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **A**<br>
*Explanation:* Fitting on the whole dataset leaks test distribution metrics into training, inflating validation scores.
</details>

### 8. For a fraud classifier where fraud is 0.1% of data, which metric beats raw accuracy?
- **A)** Mean Absolute Error (MAE)
- **B)** Inertia
- **C)** Area Under the Precision-Recall Curve (PR-AUC) or F1-Score
- **D)** Adjusted R-squared

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **C**<br>
*Explanation:* PR-AUC and F1 focus on minority class performance where accuracy is misleadingly high.
</details>


---

## 📈 Business Intelligence

### 9. In Power BI, what distinguishes a DAX Calculated Column from a DAX Measure?
- **A)** Measures only work in line charts.
- **B)** Calculated columns cannot reference other tables.
- **C)** Measures alter the underlying SQL Server schema.
- **D)** Calculated columns evaluate row-by-row at refresh (using RAM); measures evaluate dynamically.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **D**<br>
*Explanation:* Calculated columns are stored in memory per row; measures compute on-the-fly based on report filters.
</details>

### 10. Which visual best displays distribution, median, and spread across multiple categories?
- **A)** A 12-slice pie chart
- **B)** A box plot or violin plot
- **C)** A stacked area chart
- **D)** A single-value KPI card

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **B**<br>
*Explanation:* Box and violin plots display medians, quartiles, and outliers across categories.
</details>


---

## 🧮 SQL

### 11. What is the key difference between RANK() and DENSE_RANK() when there is a tie?
- **A)** RANK() throws an error on ties; DENSE_RANK() ignores ties.
- **B)** RANK() leaves gaps in numbering (1, 1, 3), while DENSE_RANK() does not (1, 1, 2).
- **C)** DENSE_RANK() requires ORDER BY; RANK() does not.
- **D)** RANK() sorts descending by default.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **B**<br>
*Explanation:* RANK() skips numbers after tied values (1, 1, 3), whereas DENSE_RANK() assigns consecutive ranks (1, 1, 2).
</details>

### 12. Why avoid wrapping an indexed date column in a function like YEAR(order_date) in a WHERE clause?
- **A)** YEAR() returns a string instead of an integer.
- **B)** It can make the predicate non-SARGable, preventing efficient index seeks or partition pruning.
- **C)** SQL engines forbid functions inside WHERE clauses.
- **D)** It automatically converts the query into a CROSS JOIN.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **B**<br>
*Explanation:* Non-SARGable expressions can prevent index seeks or partition pruning; use a date range instead.
</details>


---

## 📊 Power BI & DAX

### 13. What does REMOVEFILTERS(Sales[Region]) inside CALCULATE() accomplish?
- **A)** Deletes blank Region rows from the underlying table.
- **B)** Clears active filters on Sales[Region] during measure evaluation.
- **C)** Hides the Region slicer on the report canvas.
- **D)** Converts Region text values to integers.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **B**<br>
*Explanation:* REMOVEFILTERS() modifies filter context inside CALCULATE(), commonly used for percent-of-total calculations.
</details>

### 14. Why use USERELATIONSHIP() in a star schema with multiple date columns such as OrderDate and ShipDate?
- **A)** It activates an inactive relationship for a calculation, since only one relationship between the tables can be active at a time.
- **B)** Date tables cannot connect to fact tables without DAX.
- **C)** It merges OrderDate and ShipDate into a single column.
- **D)** It disables row-level security for date fields.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **A**<br>
*Explanation:* USERELATIONSHIP() temporarily activates an inactive relationship inside CALCULATE().
</details>


---

## 🏗️ dbt

### 15. What is the primary purpose of the {{ ref('model_name') }} Jinja function in dbt?
- **A)** Exports the model to a local CSV file.
- **B)** Builds the dependency DAG and dynamically resolves the target environment schema/table.
- **C)** Encrypts sensitive columns automatically.
- **D)** Schedules hourly cron runs.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **B**<br>
*Explanation:* ref() establishes lineage between models so dbt runs them in the right order across environments.
</details>

### 16. In a dbt incremental model, what does the is_incremental() macro check?
- **A)** Whether the source CSV file is larger than 1 GB.
- **B)** Whether the target table exists and a full refresh was not requested.
- **C)** Whether all unit tests passed on the previous run.
- **D)** Whether the warehouse is using Snowflake.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **B**<br>
*Explanation:* is_incremental() is true when the target relation exists and dbt is not running a full refresh.
</details>


---

## 🐍 Python

### 17. In pandas, why are vectorized operations preferred over .iterrows() on large DataFrames?
- **A)** .iterrows() drops null values automatically.
- **B)** Vectorized operations execute in compiled C/NumPy routines instead of slow Python loops.
- **C)** .iterrows() fails above 1,000 rows.
- **D)** Vectorized operations use zero RAM.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **B**<br>
*Explanation:* Vectorization delegates array operations to C/NumPy, avoiding Python object overhead on every row.
</details>

### 18. When reading a multi-gigabyte CSV in pandas on a machine with limited RAM, which parameter helps process it in batches?
- **A)** chunksize=50000
- **B)** index_col=False
- **C)** low_memory=False
- **D)** engine='python'

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **A**<br>
*Explanation:* chunksize returns an iterator of manageable DataFrame batches instead of loading the entire file at once.
</details>

---

## Run the quiz

- **Web:** open `index.html` directly, or deploy the repository root with GitHub Pages or Vercel.
- **Terminal:** run `python quiz.py` (Python 3; no third-party packages required).
- **Sync:** run `python sync_quiz.py` after editing `quiz.py` to regenerate the README and browser questions.
- **CI:** pushes and pull requests targeting `main` or `master` validate the questions, generated files, and CLI in [`.github/workflows/validate-quiz.yml`](.github/workflows/validate-quiz.yml).

### Deploy

- **GitHub Pages:** In **Settings → Pages**, choose **Deploy from a branch**, select `main` and `/ (root)`, then save.
- **Vercel:** Import this repository with **Other** as the framework preset and `.` as the output directory.
