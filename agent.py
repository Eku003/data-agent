import os
import logging
from dotenv import load_dotenv
from google import genai
from database import get_schema, run_sql
from google.genai import types
from chart import create_chart
from report import create_report

logging.basicConfig(
    filename="agent.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


tools = [
    {
        "function_declarations": [
            {
                "name": "get_schema",
                "description": "Get the schema of the SQLite database, including table names and column names.",
                "parameters": {
                    "type": "OBJECT",
                    "properties": {}
                }
            },
            {
                "name": "run_sql",
                "description": "Execute a read-only SQL query on the city_day table and return the results. Only SELECT and WITH queries are allowed.",
                "parameters": {
                    "type": "OBJECT",
                    "properties": {
                        "query": {
                            "type": "STRING",
                            "description": "The SQL query to execute."
                        }
                    },
                    "required": ["query"]
                }
            },
            {
                "name": "create_chart",
                "description": "Create a bar chart or line chart using labels and numerical values obtained from SQL query results.",
                "parameters": {
                    "type": "OBJECT",
                    "properties": {
                        "labels": {
                            "type": "ARRAY",
                            "items": {"type": "STRING"},
                            "description": "Names or categories to display on the x-axis."
                        },
                        "values": {
                            "type": "ARRAY",
                            "items": {"type": "NUMBER"},
                            "description": "Numerical values corresponding to each label."
                        },
                        "title": {
                            "type": "STRING",
                            "description": "Title of the chart."
                        },
                        "x_label": {
                            "type": "STRING",
                            "description": "Label for the x-axis."
                        },
                        "y_label": {
                            "type": "STRING",
                            "description": "Label for the y-axis."
                        },
                        "chart_type": {
                            "type": "STRING",
                            "enum": ["bar", "line"],
                            "description": "Type of chart to generate."
                        }
                    },
                    "required": [
                        "labels",
                        "values",
                        "title",
                        "x_label",
                        "y_label",
                        "chart_type"
                    ]
                }
            },
            {
                "name": "create_report",
                "description": "Save a Markdown report containing the analysis of the user's question.",
                "parameters": {
                    "type": "OBJECT",
                    "properties": {
                        "title": {
                            "type": "STRING",
                            "description": "Title of the report."
                        },
                        "question": {
                            "type": "STRING",
                            "description": "Original question asked by the user."
                        },
                        "analysis": {
                            "type": "STRING",
                            "description": "Analysis and findings based on actual database results."
                        },
                        "filename": {
                            "type": "STRING",
                            "description": "Filename for the report."
                        }
                    },
                    "required": ["title", "question", "analysis"]
                }
            }
        ]
    }
]

# The original user question

# The original user question
def ask_agent(user_prompt):
    logging.info(f"User question: {user_prompt}")

    # Store the conversation history
    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_prompt)]
        )
    ]

    # Agent loop: allow Gemini up to 10 steps
    for step in range(10):

        print(f"\n--- Agent Step {step + 1} ---")

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=contents,
            config={
                "tools": tools,
                "system_instruction": """
                    You are a data analysis assistant.

                    Rules:
                    1. Inspect the database schema before generating SQL queries.
                    2. Answer questions using actual database results.
                    3. Never invent data or results.
                    4. If the database does not contain the required information,
                    clearly explain the limitation.
                    5. Use valid SQLite SQL syntax.
                    6. Use LIMIT when appropriate to avoid unnecessarily large results.
                    7. Explain results in simple language.
                    8. If the user requests a chart, first obtain the required data using SQL.
                    9. Create charts only using actual database query results.
                    10. Choose an appropriate chart type: bar for comparisons and line for trends.
                    11. After creating a chart, tell the user the filename where it was saved.
                    12. If the user requests a report, first obtain the necessary information using SQL.
                    13. Reports must contain findings based on actual database results.
                    14. After creating a report, tell the user its filename.
                    15. When asked for the city, category, or record with the
                        highest or lowest value, consider whether multiple
                        records may be tied.
                    16. Do not use LIMIT 1 when the question asks for the
                        highest or lowest entity and ties are possible.
                        Return all tied entities.
                    """
            }  
        )

        # If Gemini has no more function calls, it is ready to answer
        if not response.function_calls:
            logging.info("Agent completed successfully.")
            break

        # Preserve Gemini's function-call message
        contents.append(response.candidates[0].content)

        # Store results from all requested functions
        function_response_parts = []

        for function_call in response.function_calls:

            if function_call.name == "get_schema":
                result = get_schema()

            elif function_call.name == "run_sql":
                query = function_call.args["query"]
                result = run_sql(query)
            elif function_call.name == "create_chart":
                args = function_call.args

                result = create_chart(
                    labels=args["labels"],
                    values=args["values"],
                    title=args["title"],
                    x_label=args["x_label"],
                    y_label=args["y_label"],
                    chart_type=args["chart_type"]
                )
            elif function_call.name == "create_report":
                args = function_call.args

                result = create_report(
                    title=args["title"],
                    question=args["question"],
                    analysis=args["analysis"],
                    filename=args.get("filename", "report.md")
                )

            else:
                result = "Unknown function"

            print(f"Executing: {function_call.name}")
            logging.info(f"Executing tool: {function_call.name}")
            print(f"Tool result: {result}")

            function_response_parts.append(
                types.Part.from_function_response(
                    name=function_call.name,
                    response={"result": str(result)}
                )
            )

        # Send tool results back into the conversation
        function_response_content = types.Content(
            role="user",
            parts=function_response_parts
        )

        contents.append(function_response_content)

    else:
        print("\nAgent stopped: Maximum of 10 steps reached.")
    
    return response.text

