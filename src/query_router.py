import json
import re
from src.sql_queries import run_salary_query
from src.vector_search import vector_customer_search


def clean_llm_output(raw_text: str):
    match = re.search(r"\{.*\}", raw_text, re.DOTALL)
    if not match:
        raise ValueError("No JSON object found in LLM output")
    return json.loads(match.group(0))


def route_query(llm_output, conn):
    parsed = clean_llm_output(llm_output)
    intent = parsed.get("intent")

    if intent == "salary_query":
        results, sql = run_salary_query(
            conn,
            parsed["department"].capitalize(),
            parsed["min_salary"]
        )
        return results, sql

    elif intent == "vector_search":
        results = vector_customer_search(
            conn,
            parsed["semantic_text"]
        )
        return results, "VECTOR SEARCH (pgvector similarity)"

    else:
        return [], None
