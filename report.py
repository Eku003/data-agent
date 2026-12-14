
def create_report(title, question, analysis, filename="report.md"):

    report_content = f"""# {title}

## User Question

{question}

## Analysis

{analysis}
"""

    with open(filename, "w", encoding="utf-8") as file:
        file.write(report_content)

    return f"Report saved as {filename}"
