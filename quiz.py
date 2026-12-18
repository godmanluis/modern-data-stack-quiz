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
        "question": "Why fit a scaler (e.g., StandardScaler) exclusively on the training set before splitting?",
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
    print(f"🏆 FINAL SCORE: {score}/{len(QUESTIONS)} ({(score/len(QUESTIONS))*100:.0f}%)")
    print("=" * 60)
    print("\nBreakdown by Specialization:")
    for domain, (correct, total) in domain_scores.items():
        print(f"  • {domain}: {correct}/{total}")
    print("\nThanks for playing!\n")

if __name__ == "__main__":
    run_quiz()
