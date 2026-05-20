from dotenv import load_dotenv
load_dotenv() # Load all the environment variables from the .env files
import streamlit as st
import google.generativeai as genai
import os
import sqlite3

# Configure the API key for Google Generative AI
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Function to load the Google Gemini model and provide SQL query as response
def get_gemini_response(question, prompt):
    model = genai.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content([prompt[0], question]) # Gemini handles system instructions best when separated
    
    # Clean the response to ensure no markdown backticks are left over
    query = response.text.strip()
    if query.startswith("```sql"):
        query = query.split("```sql")[1].split("```")[0].strip()
    elif query.startswith("```"):
        query = query.split("```")[1].split("```")[0].strip()
        
    return query

# Function to retrieve the SQL query from the response and execute it on the database
def read_sql_query(sql, db="sales_master.db"): # Confirmed database name matches your setup script
    try:
        conn = sqlite3.connect(db)
        cur = conn.cursor()
        cur.execute(sql)
        rows = cur.fetchall()
        
        # Get column names to display beautifully in Streamlit
        columns = [description[0] for description in cur.description]
        
        conn.close()
        return rows, columns
    except Exception as e:
        return str(e), []

# Defining the detailed prompt with diverse examples for few-shot prompting
prompt = [
    """
    You are an expert SQL query generator. Your job is to convert natural language questions into highly accurate SQLite queries.
    
    The database name is sales_master.db and it contains the following tables and schemas:
    1. Customers (CustomerID, FullName, Country, JoinDate)
    2. Products (ProductID, ProductName, Category, Price)
    3. Orders (OrderID, CustomerID, ProductID, OrderDate, Quantity)

    CRITICAL RULES:
    - Return ONLY the executable SQL query. 
    - Do NOT wrap the query in markdown blockquotes like ```sql ... ```.
    - Do NOT include any conversational filler, explanations, or text before/after the query.
    - Match text criteria case-insensitively or exactly as provided in the examples.

    Here are some examples of expected inputs and outputs:
    
    Example 1:
    Question: What are the names of the customers where country is USA?
    SQL Command: SELECT FullName FROM Customers WHERE Country = 'USA';

    Example 2:
    Question: Show me all products in the Electronics category.
    SQL Command: SELECT * FROM Products WHERE Category = 'Electronics';

    Example 3:
    Question: How many total orders have been placed?
    SQL Command: SELECT COUNT(*) FROM Orders;

    Example 4:
    Question: What did Marcus Johnson buy?
    SQL Command: SELECT Products.ProductName FROM Orders JOIN Customers ON Orders.CustomerID = Customers.CustomerID JOIN Products ON Orders.ProductID = Products.ProductID WHERE Customers.FullName = 'Marcus Johnson';

    Example 5:
    Question: List all orders with customer name, product name, and total revenue sorted by highest revenue.
    SQL Command: SELECT Customers.FullName, Products.ProductName, (Orders.Quantity * Products.Price) AS TotalRevenue FROM Orders JOIN Customers ON Orders.CustomerID = Customers.CustomerID JOIN Products ON Orders.ProductID = Products.ProductID ORDER BY TotalRevenue DESC;

    Example 6:
    Question: Which product category has generated the most revenue?
    SQL Command: SELECT Products.Category, SUM(Orders.Quantity * Products.Price) AS CategoryRevenue FROM Orders JOIN Products ON Orders.ProductID = Products.ProductID GROUP BY Products.Category ORDER BY CategoryRevenue DESC LIMIT 1;
    """
]

# --- Streamlit UI Configuration ---
st.set_page_config(page_title="Text to SQL Query LLM App", page_icon="", layout="centered")
st.header("Gemini End-to-End Text-to-SQL Application")

# User input text box
question = st.text_input("Ask a question about your Sales Database:", key="input", placeholder="e.g., What did Marcus Johnson buy?")

submit = st.button("Generate & Run Query")

# If submit is clicked
if submit:
    if question.strip() == "":
        st.warning("Please enter a valid question.")
    else:
        with st.spinner("Analyzing question and querying database..."):
            # 1. Get generated query from Gemini
            generated_sql = get_gemini_response(question, prompt)
            
            # Display the generated SQL code cleanly
            st.subheader("Generated SQL Query:")
            st.code(generated_sql, language="sql")
            
            # 2. Execute query against SQLite database
            db_response, columns = read_sql_query(generated_sql, "sales_master.db")
            
            # 3. Present results
            st.subheader("Query Results:")
            if isinstance(db_response, str):
                st.error(f"SQL Error execution failed: {db_response}")
            elif len(db_response) == 0:
                st.info("No records found matching this query.")
            else:
                # Use standard list display or a neat dataframe view
                import pandas as pd
                df = pd.DataFrame(db_response, columns=columns)
                df.columns = [col.replace("COUNT(*)", "Total Count") for col in df.columns] # Optional: Rename COUNT(*) for better display
                st.dataframe(df, use_container_width=True, hide_index=True)
                
