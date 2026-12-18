"""Generate README quiz content and browser question data from quiz.py."""

import ast
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
QUESTION_KEYS = {"domain", "question", "options", "answer", "explanation"}
OPTION_KEYS = {"A", "B", "C", "D"}
DOMAIN_HEADERS = {
    "Data Engineering": "🛠️ Data Engineering",
    "Analytics Engineering": "🏗️ Analytics Engineering",
    "Data Science & ML": "🤖 Data Science & Machine Learning",
    "Business Intelligence": "📈 Business Intelligence",
    "SQL": "🧮 SQL",
    "Power BI DAX": "📊 Power BI & DAX",
    "dbt": "🏗️ dbt",
    "Python": "🐍 Python",
}


def load_questions():
    source = (ROOT / "quiz.py").read_text(encoding="utf-8")
    module = ast.parse(source, filename="quiz.py")
    for node in module.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "QUESTIONS"
            for target in node.targets
        ):
            questions = ast.literal_eval(node.value)
            break
    else:
        raise ValueError("quiz.py must define QUESTIONS as a literal list.")

    if not isinstance(questions, list) or not questions:
        raise ValueError("QUESTIONS must be a non-empty list.")

    seen = set()
    for index, question in enumerate(questions, 1):
        if not isinstance(question, dict) or set(question) != QUESTION_KEYS:
            raise ValueError(f"Question {index} must contain exactly {sorted(QUESTION_KEYS)}.")
        if not all(isinstance(question[key], str) and question[key].strip()
                   for key in ("domain", "question", "answer", "explanation")):
            raise ValueError(f"Question {index} has a missing or invalid text field.")
        text = question["question"]
        if text in seen:
            raise ValueError(f"Question {index} duplicates an earlier question.")
        seen.add(text)
        options = question["options"]
        if not isinstance(options, dict) or set(options) != OPTION_KEYS:
            raise ValueError(f"Question {index} must have options A, B, C, and D.")
        if question["answer"] not in options:
            raise ValueError(f"Question {index} has an invalid answer key.")
        if not all(isinstance(option, str) and option.strip() for option in options.values()):
            raise ValueError(f"Question {index} has an empty or invalid option.")

    return questions


def render_readme(questions):
    lines = [
        "# 📊 Modern Data Stack & Specializations Quiz",
        "",
        "Test your practical knowledge across **Data Engineering**, **Analytics Engineering**, "
        "**Data Science**, **Business Intelligence**, **SQL**, **dbt**, **Power BI / DAX**, "
        "and **Python**.",
        "",
        "> **Try it in your browser:** open [`index.html`](index.html). "
        "To play in your terminal, run `python quiz.py`.",
        "",
        "The repository includes this collapsible-answer Markdown quiz, a browser-based quiz "
        "with topic filters, and a zero-dependency Python CLI. The questions in `quiz.py` are "
        "the source of truth for this README and the browser quiz.",
        "",
        "To regenerate the README and browser questions after editing the CLI quiz, run "
        "`python sync_quiz.py`.",
        "",
        "---",
        "",
    ]

    current_domain = None
    for index, question in enumerate(questions, 1):
        domain = question["domain"]
        if domain != current_domain:
            if current_domain is not None:
                lines.extend(["", "---", ""])
            lines.extend([f"## {DOMAIN_HEADERS.get(domain, domain)}", ""])
            current_domain = domain

        lines.extend([
            f"### {index}. {question['question']}",
            *[
                f"- **{key})** {question['options'][key]}"
                for key in ("A", "B", "C", "D")
            ],
            "",
            "<details>",
            "<summary><b>Click to reveal answer</b></summary>",
            "",
            f"**Correct Answer:** **{question['answer']}**<br>",
            f"*Explanation:* {question['explanation']}",
            "</details>",
            "",
        ])

    lines.extend([
        "---",
        "",
        "## Run the quiz",
        "",
        "- **Web:** open `index.html` directly, or deploy the repository root with GitHub Pages or Vercel.",
        "- **Terminal:** run `python quiz.py` (Python 3; no third-party packages required).",
        "- **Sync:** run `python sync_quiz.py` after editing `quiz.py` to regenerate the README and browser questions.",
        "- **CI:** pushes and pull requests targeting `main` or `master` validate the questions, generated files, and CLI in [`.github/workflows/validate-quiz.yml`](.github/workflows/validate-quiz.yml).",
        "",
        "### Deploy",
        "",
        "- **GitHub Pages:** In **Settings → Pages**, choose **Deploy from a branch**, select `main` and `/ (root)`, then save.",
        "- **Vercel:** Import this repository with **Other** as the framework preset and `.` as the output directory.",
        "",
    ])
    return "\n".join(lines)


def render_browser_questions(questions):
    browser_questions = []
    for question in questions:
        browser_questions.append({
            "domain": question["domain"],
            "question": question["question"],
            "options": [question["options"][key] for key in ("A", "B", "C", "D")],
            "answer": ord(question["answer"]) - ord("A"),
            "explanation": question["explanation"],
        })
    return json.dumps(browser_questions, ensure_ascii=False, indent=6).replace(
        "</", "<\\/"
    ).replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


def sync_index(questions):
    path = ROOT / "index.html"
    html = path.read_text(encoding="utf-8")
    data_block = (
        "    // QUESTIONS_DATA_START\n"
        "    const ALL_QUESTIONS = "
        f"{render_browser_questions(questions)};\n"
        "    // QUESTIONS_DATA_END"
    )

    marker_pattern = re.compile(
        r"(?ms)^    // QUESTIONS_DATA_START\n.*?^    // QUESTIONS_DATA_END$"
    )
    if marker_pattern.search(html):
        updated, count = marker_pattern.subn(lambda _: data_block, html, count=1)
    else:
        original_pattern = re.compile(
            r"(?ms)^    const ALL_QUESTIONS = \[.*?^    \];"
        )
        updated, count = original_pattern.subn(lambda _: data_block, html, count=1)
    if count != 1:
        raise ValueError("index.html must contain one generated question-data block.")
    path.write_text(updated, encoding="utf-8")


def main():
    questions = load_questions()
    (ROOT / "README.md").write_text(render_readme(questions), encoding="utf-8")
    sync_index(questions)
    print(f"Generated README.md and index.html from {len(questions)} questions.")


if __name__ == "__main__":
    main()
