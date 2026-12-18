# 📊 Modern Data Stack & Specializations Quiz

Test your practical knowledge across **Data Engineering**, **Analytics Engineering**, **Data Science**, **Business Intelligence**, **SQL**, **dbt**, **Power BI / DAX**, and **Python**.

> **Try it in your browser:** open [`index.html`](index.html). To play in your terminal, run `python quiz.py`.

The repository includes a collapsible-answer Markdown quiz, a browser-based quiz with topic filters, and a zero-dependency Python CLI. The CLI includes additional stack-specific questions.

---

## 🛠️ Data Engineering

### 1. What is a primary advantage of the ELT (Extract, Load, Transform) pattern over traditional ETL in modern cloud data warehouses?
- **A)** It minimizes raw data storage costs by filtering everything before landing.
- **B)** It completely eliminates the need for schema definitions.
- **C)** It leverages the elastic compute power of the cloud data warehouse to transform data after loading.
- **D)** It ensures real-time streaming with zero pipeline lag.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **C**  
*Explanation:* ELT pushes heavy transformations down into scalable cloud warehouses (e.g., Snowflake, BigQuery, Databricks) rather than relying on external transformation servers.
</details>

---

### 2. In stream processing frameworks like Apache Flink or Kafka Streams, what does a "tumbling window" do?
- **A)** Groups events into contiguous, non-overlapping time intervals.
- **B)** Creates overlapping time-based intervals that slide forward continuously.
- **C)** Triggers computations only when the data stream goes idle for a set threshold.
- **D)** Retains data indefinitely in a compact topic log.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **A**  
*Explanation:* Tumbling windows slice a continuous stream into fixed-size, non-overlapping chunks (e.g., every 5 minutes). Overlapping intervals describe a *sliding window*.
</details>

---

### 3. In a columnar cloud data warehouse, what is the primary benefit of partitioning a large table by a date column?
- **A)** It allows query engines to skip scanning entire chunks of irrelevant data (partition pruning).
- **B)** It automatically encrypts the data at rest using AES-256.
- **C)** It forces the database to maintain a B-tree index on every single text column.
- **D)** It converts string columns into integer hash codes to save RAM.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **A**  
*Explanation:* Partition pruning enables the query engine to ignore storage blocks outside the query's date filter, dramatically reducing scan costs and latency.
</details>

---

## 🏗️ Analytics Engineering

### 4. In a star schema data warehouse design, what typically characterizes a Dimension table?
- **A)** It contains high-volume, frequently updated transactional measurements and foreign keys.
- **B)** It is heavily normalized into 3NF or BCNF to reduce storage.
- **C)** It contains only aggregated summary numbers pre-computed daily.
- **D)** It stores descriptive attributes (e.g., customer name, store region) and a primary key used to slice facts.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **D**  
*Explanation:* Dimension tables provide the "who, what, where, and when" descriptive context for numeric metrics stored in fact tables.
</details>

---

### 5. When using dbt (Data Build Tool), which materialization strategy processes only new or updated records since the last run and appends them to the target table?
- **A)** `view`
- **B)** `incremental`
- **C)** `table`
- **D)** `ephemeral`

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **B**  
*Explanation:* The `incremental` materialization inserts or updates only new records since the last run, saving compute time on large datasets.
</details>

---

### 6. In modern analytics engineering, what is a generic data assertion (like `not_null` and `unique` in dbt) primarily designed to catch?
- **A)** Syntax errors in the underlying warehouse engine compiler.
- **B)** Slow execution times of heavy window functions.
- **C)** Excessive cloud storage billing spikes.
- **D)** Violations of business logic and data integrity assumptions before downstream consumption.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **D**  
*Explanation:* Data assertions act as automated unit tests for data, catching broken primary keys or unexpected nulls before BI tools consume the tables.
</details>

---

## 🤖 Data Science & Machine Learning

### 7. Why should you split your data first, then fit a scaler (e.g., `StandardScaler`) or imputer exclusively on the training set?
- **A)** It prevents data leakage, where information from the test set subtly informs the training process.
- **B)** It reduces the memory footprint of the NumPy arrays during cross-validation.
- **C)** It forces the test set to have a mean of zero and standard deviation of one.
- **D)** It is required by scikit-learn syntax rules to avoid a compilation error.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **A**  
*Explanation:* Fitting preprocessing transformers on the full dataset leaks test set statistics (mean, variance) into training, leading to overly optimistic validation scores.
</details>

---

### 8. You are building a fraud detection classifier where fraudulent transactions represent only 0.1% of all data. Which evaluation metric is generally more informative than raw accuracy?
- **A)** Mean Absolute Error (MAE)
- **B)** Inertia
- **C)** Area Under the Precision-Recall Curve (PR-AUC) or F1-Score
- **D)** Adjusted R-squared

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **C**  
*Explanation:* In severely imbalanced datasets, a dummy model predicting "not fraud" gets 99.9% accuracy. PR-AUC and F1-Score directly evaluate performance on the rare minority class.
</details>

---

## 📈 Business Intelligence

### 9. In Microsoft Power BI, what is a key difference between a DAX Calculated Column and a DAX Measure?
- **A)** Measures can only be used in line charts, while calculated columns work in slicers.
- **B)** Calculated columns cannot reference other tables, unlike measures.
- **C)** Measures permanently alter the underlying database schema in SQL Server.
- **D)** Calculated columns are evaluated row-by-row during data refresh and consume model memory, whereas measures are evaluated on-the-fly in context.

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **D**  
*Explanation:* Calculated columns materialize static values for every row in RAM during refresh, whereas measures calculate dynamically based on visual filter context.
</details>

---

### 10. Which visualization choice is most effective for displaying the distribution, median, and spread of continuous numerical data across multiple categorical groups?
- **A)** A pie chart with 12 slices
- **B)** A box plot or violin plot
- **C)** A stacked area chart
- **D)** A standard single-value KPI card

<details>
<summary><b>Click to reveal answer</b></summary>

**Correct Answer:** **B**  
*Explanation:* Box plots and violin plots clearly summarize medians, interquartile ranges (spread), and outliers across multiple categories.
</details>

---

## Run the quiz

- **Web:** open `index.html` directly, or deploy the repository root with GitHub Pages or Vercel.
- **Terminal:** run `python quiz.py` (Python 3; no third-party packages required).
- **CI:** pushes and pull requests targeting `main` or `master` run the quiz integrity and CLI checks in [`.github/workflows/validate-quiz.yml`](.github/workflows/validate-quiz.yml).

### Deploy

- **GitHub Pages:** In **Settings → Pages**, choose **Deploy from a branch**, select `main` and `/ (root)`, then save.
- **Vercel:** Import this repository with **Other** as the framework preset and `.` as the output directory.
