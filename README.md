# Natural Language Search with PostgreSQL and pgvector

A powerful natural language search application that combines traditional SQL queries with vector similarity search using PostgreSQL and the pgvector extension. This project allows users to ask questions in plain English and get relevant results from a database.

## Features

- **Natural Language Query Processing**: Parse user queries using LLM to understand intent and extract relevant information
- **Hybrid Search**: Route queries between SQL-based searches and vector similarity searches
- **Streamlit Web Interface**: User-friendly web application for querying the database
- **PostgreSQL Integration**: Leverages PostgreSQL with pgvector for efficient vector operations
- **Modular Architecture**: Clean separation of concerns with dedicated modules for parsing, routing, and searching

## Prerequisites

- Python 3.8+
- PostgreSQL with pgvector extension
- OpenAI API key (for LLM parsing)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd nl-search-project
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your PostgreSQL database with pgvector extension.

4. Create a `.env` file in the root directory with your database credentials:
```
DB_NAME=your_database_name
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
OPENAI_API_KEY=your_openai_api_key
```

## Database Setup

1. Create the necessary tables in your PostgreSQL database.

2. Run the sample data insertion script:
```bash
python scripts/insert_sample_data.py
```

3. Generate embeddings for vector search:
```bash
python scripts/generate_embeddings.py
```

## Usage

1. Start the Streamlit application:
```bash
streamlit run src/app.py
```

2. Open your browser and navigate to the provided URL.

3. Enter natural language queries in the text input field.

4. Click "Search" to get results.

5. Use the "Show SQL" checkbox to view the generated SQL queries.

## Project Structure

```
nl-search-project/
├── src/
│   ├── app.py                 # Main Streamlit application
│   ├── db.py                  # Database connection utilities
│   ├── embeddings.py          # Embedding generation and management
│   ├── llm_parser.py          # LLM-based query parsing
│   ├── sql_queries.py         # SQL query generation
│   └── vector_search.py       # Vector similarity search
├── scripts/
│   ├── insert_sample_data.py  # Sample data insertion
│   └── generate_embeddings.py # Embedding generation script
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
└── .gitignore                 # Git ignore rules
```

## How It Works

1. **Query Parsing**: The LLM parser analyzes the natural language query to extract intent, entities, and search criteria.

2. **Query Routing**: Based on the parsed query, the system decides whether to perform a traditional SQL query or a vector similarity search.

3. **Execution**: The appropriate search method is executed against the PostgreSQL database.

4. **Results Display**: Results are presented in the Streamlit interface, with options to view the underlying SQL.

## Future Improvements

Some possible improvements include:

- Adding pgvector HNSW indexes for faster similarity search
- Improving entity extraction for more complex queries
- Supporting multi-table hybrid queries
- Adding user feedback to improve ranking

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License.