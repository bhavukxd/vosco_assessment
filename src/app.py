import streamlit as st
from src.db import get_connection
from src.llm_parser import parse_query
from src.query_router import route_query

st.title("Natural Language Search (PostgreSQL + pgvector)")

# Initialize session state
if "results" not in st.session_state:
    st.session_state.results = None
if "sql_used" not in st.session_state:
    st.session_state.sql_used = None
if "llm_output" not in st.session_state:
    st.session_state.llm_output = None

query = st.text_input("Ask a question")

if st.button("Search"):
    conn = get_connection()

    llm_output = parse_query(query)
    results, sql_used = route_query(llm_output, conn)

    # Save to session state
    st.session_state.results = results
    st.session_state.sql_used = sql_used
    st.session_state.llm_output = llm_output

# Show stored outputs
if st.session_state.llm_output:
    st.subheader("LLM Output")
    st.code(st.session_state.llm_output)

if st.session_state.results is not None:
    st.subheader("Results")

    if not st.session_state.results:
        st.warning("No results found")
    else:
        for row in st.session_state.results:
            st.success(row)

    if st.session_state.sql_used and st.checkbox("Show SQL"):
        st.subheader("Executed SQL")
        st.code(st.session_state.sql_used)
