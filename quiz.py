import time

QUESTIONS = [
    {
        "domain": "Data Engineering",
        "question": "What is a primary advantage of the ELT pattern over traditional ETL in cloud warehouses?",
        "options": {
            "A": "Minimizes raw data storage costs by filtering everything before landing.",
            "B": "Completely eliminates the need for schema definitions.",
            "C": "Leverages elastic cloud warehouse compute to transform data after loading.",
            "D": "Ensures real-time streaming with zero pipeline lag."
        },
        "answer": "C",
        "explanation": "ELT pushes heavy transformations into scalable cloud warehouses (Snowflake, BigQuery, Databricks)."
    },
    {
        "domain": "Data Engineering",
        "question": "In stream processing (Flink, Kafka Streams), what does a 'tumbling window' do?",
        "options": {
            "A": "Groups events into contiguous, non-overlapping time intervals.",
            "B": "Creates overlapping intervals that slide forward continuously.",
            "C": "Triggers computations only when the stream goes idle.",
            "D": "Retains data indefinitely in a compact topic log."
        },
        "answer": "A",
        "explanation": "Tumbling windows slice streams into fixed-size, non-overlapping chunks (e.g., every 5 minutes)."
    },
    {
        "domain": "Data Engineering",
        "question": "In a columnar cloud warehouse, what is the primary benefit of partitioning a table by date?",
        "options": {
            "A": "Allows query engines to skip scanning irrelevant data blocks (partition pruning).",
            "B": "Automatically encrypts data at rest using AES-256.",
            "C": "Maintains a B-tree index on every text column.",
            "D": "Converts strings into integer hashes to save RAM."
        },
        "answer": "A",
        "explanation": "Partition pruning lets the engine ignore storage blocks outside your date filter, saving cost and time."
    },
    {
        "domain": "Analytics Engineering",
        "question": "In a star schema design, what typically characterizes a Dimension table?",
        "options": {
            "A": "Contains high-volume transactional measurements and foreign keys.",
            "B": "Heavily normalized into 3NF/BCNF to save storage.",
            "C": "Contains only pre-computed daily summary numbers.",
            "D": "Stores descriptive attributes (customer, region) and a primary key to slice facts."
        },
        "answer": "D",
        "explanation": "Dimensions provide the descriptive 'who, what, where, when' context for numeric fact tables."
    },
    {
        "domain": "Analytics Engineering",
        "question": "In dbt, which materialization strategy processes only new/updated records since the last run?",
        "options": {
            "A": "view",
            "B": "incremental",
            "C": "table",
            "D": "ephemeral"
        },
        "answer": "B",
        "explanation": "Incremental models insert or update only new records, avoiding full table rebuilds."
    },
    {
        "domain": "Analytics Engineering",
        "question": "What are generic data assertions (like `not_null` and `unique` in dbt) designed to catch?",
        "options": {
            "A": "Syntax errors in the warehouse compiler.",
            "B": "Slow execution times of window functions.",
            "C": "Cloud storage billing spikes.",
            "D": "Violations of business logic and data integrity before downstream BI usage."
        },
        "answer": "D",
        "explanation": "Assertions act as unit tests for your data tables before stakeholders query them."
    },
    {
        "domain": "Data Science & ML",
        "question": "Why should you split your data first, then fit a scaler (e.g., StandardScaler) exclusively on the training set?",
        "options": {
            "A": "Prevents data leakage from test set statistics into the training process.",
            "B": "Reduces NumPy array memory footprint.",
            "C": "Forces the test set to have a mean of zero.",
            "D": "Required by scikit-learn to avoid syntax errors."
        },
        "answer": "A",
        "explanation": "Fitting on the whole dataset leaks test distribution metrics into training, inflating validation scores."
    },
    {
        "domain": "Data Science & ML",
        "question": "For a fraud classifier where fraud is 0.1% of data, which metric beats raw accuracy?",
        "options": {
            "A": "Mean Absolute Error (MAE)",
            "B": "Inertia",
            "C": "Area Under the Precision-Recall Curve (PR-AUC) or F1-Score",
            "D": "Adjusted R-squared"
        },
        "answer": "C",
        "explanation": "PR-AUC and F1 focus on minority class performance where accuracy is misleadingly high."
    },
    {
        "domain": "Business Intelligence",
        "question": "In Power BI, what distinguishes a DAX Calculated Column from a DAX Measure?",
        "options": {
            "A": "Measures only work in line charts.",
            "B": "Calculated columns cannot reference other tables.",
            "C": "Measures alter the underlying SQL Server schema.",
            "D": "Calculated columns evaluate row-by-row at refresh (using RAM); measures evaluate dynamically."
        },
        "answer": "D",
        "explanation": "Calculated columns are stored in memory per row; measures compute on-the-fly based on report filters."
    },
    {
        "domain": "Business Intelligence",
        "question": "Which visual best displays distribution, median, and spread across multiple categories?",
        "options": {
            "A": "A 12-slice pie chart",
            "B": "A box plot or violin plot",
            "C": "A stacked area chart",
            "D": "A single-value KPI card"
        },
        "answer": "B",
        "explanation": "Box and violin plots display medians, quartiles, and outliers across categories."
    },
    {
        "domain": "SQL",
        "question": "What is the key difference between RANK() and DENSE_RANK() when there is a tie?",
        "options": {
            "A": "RANK() throws an error on ties; DENSE_RANK() ignores ties.",
            "B": "RANK() leaves gaps in numbering (1, 1, 3), while DENSE_RANK() does not (1, 1, 2).",
            "C": "DENSE_RANK() requires ORDER BY; RANK() does not.",
            "D": "RANK() sorts descending by default."
        },
        "answer": "B",
        "explanation": "RANK() skips numbers after tied values (1, 1, 3), whereas DENSE_RANK() assigns consecutive ranks (1, 1, 2)."
    },
    {
        "domain": "SQL",
        "question": "Why avoid wrapping an indexed date column in a function like YEAR(order_date) in a WHERE clause?",
        "options": {
            "A": "YEAR() returns a string instead of an integer.",
            "B": "It can make the predicate non-SARGable, preventing efficient index seeks or partition pruning.",
            "C": "SQL engines forbid functions inside WHERE clauses.",
            "D": "It automatically converts the query into a CROSS JOIN."
        },
        "answer": "B",
        "explanation": "Non-SARGable expressions can prevent index seeks or partition pruning; use a date range instead."
    },
    {
        "domain": "Power BI DAX",
        "question": "What does REMOVEFILTERS(Sales[Region]) inside CALCULATE() accomplish?",
        "options": {
            "A": "Deletes blank Region rows from the underlying table.",
            "B": "Clears active filters on Sales[Region] during measure evaluation.",
            "C": "Hides the Region slicer on the report canvas.",
            "D": "Converts Region text values to integers."
        },
        "answer": "B",
        "explanation": "REMOVEFILTERS() modifies filter context inside CALCULATE(), commonly used for percent-of-total calculations."
    },
    {
        "domain": "Power BI DAX",
        "question": "Why use USERELATIONSHIP() in a star schema with multiple date columns such as OrderDate and ShipDate?",
        "options": {
            "A": "It activates an inactive relationship for a calculation, since only one relationship between the tables can be active at a time.",
            "B": "Date tables cannot connect to fact tables without DAX.",
            "C": "It merges OrderDate and ShipDate into a single column.",
            "D": "It disables row-level security for date fields."
        },
        "answer": "A",
        "explanation": "USERELATIONSHIP() temporarily activates an inactive relationship inside CALCULATE()."
    },
    {
        "domain": "dbt",
        "question": "What is the primary purpose of the {{ ref('model_name') }} Jinja function in dbt?",
        "options": {
            "A": "Exports the model to a local CSV file.",
            "B": "Builds the dependency DAG and dynamically resolves the target environment schema/table.",
            "C": "Encrypts sensitive columns automatically.",
            "D": "Schedules hourly cron runs."
        },
        "answer": "B",
        "explanation": "ref() establishes lineage between models so dbt runs them in the right order across environments."
    },
    {
        "domain": "dbt",
        "question": "In a dbt incremental model, what does the is_incremental() macro check?",
        "options": {
            "A": "Whether the source CSV file is larger than 1 GB.",
            "B": "Whether the target table exists and a full refresh was not requested.",
            "C": "Whether all unit tests passed on the previous run.",
            "D": "Whether the warehouse is using Snowflake."
        },
        "answer": "B",
        "explanation": "is_incremental() is true when the target relation exists and dbt is not running a full refresh."
    },
    {
        "domain": "Python",
        "question": "In pandas, why are vectorized operations preferred over .iterrows() on large DataFrames?",
        "options": {
            "A": ".iterrows() drops null values automatically.",
            "B": "Vectorized operations execute in compiled C/NumPy routines instead of slow Python loops.",
            "C": ".iterrows() fails above 1,000 rows.",
            "D": "Vectorized operations use zero RAM."
        },
        "answer": "B",
        "explanation": "Vectorization delegates array operations to C/NumPy, avoiding Python object overhead on every row."
    },
    {
        "domain": "Python",
        "question": "When reading a multi-gigabyte CSV in pandas on a machine with limited RAM, which parameter helps process it in batches?",
        "options": {
            "A": "chunksize=50000",
            "B": "index_col=False",
            "C": "low_memory=False",
            "D": "engine='python'"
        },
        "answer": "A",
        "explanation": "chunksize returns an iterator of manageable DataFrame batches instead of loading the entire file at once."
    }
]

def run_quiz():
    print("\n" + "=" * 60)
    print("📊 MODERN DATA STACK & SPECIALIZATIONS QUIZ")
    print("=" * 60)

    score = 0
    domain_scores = {}

    for idx, q in enumerate(QUESTIONS, 1):
        domain = q["domain"]
        domain_scores.setdefault(domain, [0, 0])
        domain_scores[domain][1] += 1

        print(f"\n[{idx}/{len(QUESTIONS)}] Domain: {domain}")
        print(f"Q: {q['question']}\n")
        for key, text in q["options"].items():
            print(f"  {key}) {text}")

        while True:
            choice = input("\nYour answer (A/B/C/D): ").strip().upper()
            if choice in q["options"]:
                break
            print("Invalid input. Please enter A, B, C, or D.")

        if choice == q["answer"]:
            print("✅ Correct!")
            score += 1
            domain_scores[domain][0] += 1
        else:
            print(f"❌ Incorrect. The correct answer was {q['answer']}.")

        print(f"💡 {q['explanation']}")
        time.sleep(0.5)

    print("\n" + "=" * 60)
    print(f"🏆 FINAL SCORE: {score}/{len(QUESTIONS)} ({(score / len(QUESTIONS)) * 100:.0f}%)")
    print("=" * 60)
    print("\nBreakdown by Specialization:")
    for domain, (correct, total) in domain_scores.items():
        print(f"  • {domain}: {correct}/{total}")
    print("\nThanks for playing!\n")

if __name__ == "__main__":
    run_quiz()
