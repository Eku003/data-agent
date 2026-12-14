# AI-Powered Data Analysis Agent

An AI-powered data analysis agent built with **Python, Google Gemini, SQLite, Pandas, and Matplotlib**. It interprets natural-language questions, generates SQL queries, retrieves information from a database, and produces charts and analytical reports.

## Features

- **Natural Language to SQL:** Ask questions about the dataset in plain English.
- **Database Inspection:** Automatically inspects the database schema before generating queries.
- **SQL Execution:** Executes read-only SQL queries against a SQLite database.
- **Agentic Tool Calling:** Uses Gemini function calling to decide which tools to execute and when.
- **Data Visualization:** Generates bar charts and line charts using Matplotlib.
- **Report Generation:** Creates Markdown reports containing analytical findings.
- **Logging:** Records agent activity and tool executions.
- **Evaluation Framework:** Tests the agent against 20 predefined questions using independently calculated expected answers.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| Google Gemini | LLM and reasoning |
| Google Gen AI SDK | Model interaction and function calling |
| SQLite | Data storage and SQL queries |
| Pandas | Dataset processing |
| Matplotlib | Chart generation |
| python-dotenv | Environment variable management |
| uv | Python project and dependency management |

## Project Structure

```text
data-agent/
│
├── agent.py                  # Main AI agent and tool-calling loop
├── database.py               # Database schema and SQL execution
├── setup_db.py               # Creates SQLite database from CSV
├── chart.py                  # Chart generation
├── report.py                 # Markdown report generation
│
├── evaluation_questions.py   # Evaluation questions
├── expected_answers.py       # Independently calculated answers
├── generate_answers.py       # Generates expected answers
├── evaluate.py               # Runs agent evaluation
├── evaluate_answers.py       # Compares answers with expected results
│
├── test_agent.py             # Agent testing
├── test_chart.py             # Chart testing
├── test_report.py            # Report testing
│
├── city_day.csv              # Air quality dataset
├── air_quality.db            # Locally generated database
├── evaluation_results.json   # Saved evaluation results
│
├── .env                      # Local only: API key
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Dataset

The project uses the **City Day Air Quality Dataset**, containing daily air-quality measurements from multiple Indian cities.

- Records: 29,531
- Cities: 26
- Columns: 16
- Important measurements: PM2.5, PM10, NO, NO2, NOx, NH3, CO, SO2, O3, and AQI.

The dataset also includes AQI categories such as Good, Satisfactory, Moderate, Poor, Very Poor, and Severe.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Eku003/data-agent.git
cd data-agent
```

### 2. Install dependencies

Install [uv](https://docs.astral.sh/uv/) if it is not already installed.

```bash
uv sync
```

### 3. Configure the API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Obtain an API key through Google AI Studio.

### 4. Create the database

```bash
uv run python setup_db.py
```

This reads `city_day.csv` and creates `air_quality.db`.

### 5. Run the agent

Import `ask_agent()` from `agent.py` in your own Python script, or use the provided test script:

```bash
uv run python test_agent.py
```

## Example Usage

**Question:**

> Which city has the most recorded observations?

**Agent workflow:**

1. Inspects the database schema.
2. Generates and executes SQL queries.
3. Identifies cities with the maximum observation count.
4. Returns the result in natural language.

**Result:**

Six cities share the maximum of 2,009 observations:

- Ahmedabad
- Bengaluru
- Chennai
- Delhi
- Lucknow
- Mumbai

The agent also supports questions involving averages, rankings, filtering, missing values, and AQI categories.

## Charts and Reports

The agent can generate visualizations using Matplotlib and save analytical reports in Markdown format.

Supported chart types:
- Bar charts
- Line charts

Reports include the user's question and the corresponding analysis.

## Evaluation

The agent was tested against a set of 20 predefined questions covering:

- Basic SQL queries
- Filtering and aggregation
- Data quality and missing values
- Comparative analysis
- Complex analytical questions

**Initial evaluation result: 20/20 passed (100%).**

This score represents the current test set, not a guarantee of accuracy on all possible questions. One saved evaluation response was manually updated after verifying the agent's corrected answer through a direct test.

Run the evaluation:

```bash
uv run python evaluate.py
uv run python evaluate_answers.py
```

## Future Improvements

- Improve automated evaluation and retry failed questions.
- Add more datasets and database support.
- Improve SQL validation and execution safeguards.
- Support additional visualization types.
- Add an interactive user interface.
- Improve handling of ambiguous questions and edge cases.

## Author

Developed as a hands-on project to explore LLM-powered agents, function calling, SQL-based data analysis, and automated evaluation.

**Note:** Files marked as locally generated or local-only are not included in the GitHub repository. The SQLite database is created from `city_day.csv` using `setup_db.py`. The `.env` file stores the Gemini API key and must never be committed to version control.
