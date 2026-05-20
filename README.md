# Text-2-SQL Application for Non-Technical Users

This is a foundational, end-to-end Text-to-SQL application designed to demonstrate how generative artificial intelligence can democratize data access. The project bridges the gap between non-technical stakeholders and relational databases by translating plain English questions into functional, structured SQL queries.

The application uses a simple web interface to take user inputs, interprets the business logic using a Large Language Model, and retrieves live records from a local relational database.

---

## Technical Stack & Features
* **Database Engine:** Native `sqlite3` (SQLite) for lightweight, zero-configuration local storage.
* **Natural Language Processing:** Translates plain English business questions into precise SQL syntax using Gemini 2.5 Flash.
* **Schema Understanding:** Handles multi-table operations (JOINs), filtering clauses, and mathematical aggregations via structured few-shot prompting.
* **Interactive UI:** Built with Streamlit to render query results into clean, readable data tables for the end-user.

---

## Default Database Schema
Out of the box, the application runs against a sample SQLite relational database (`sales_master.db`) with the following structure:
* **Customers:** `CustomerID`, `FullName`, `Country`, `JoinDate`
* **Products:** `ProductID`, `ProductName`, `Category`, `Price`
* **Orders:** `OrderID`, `CustomerID`, `ProductID`, `OrderDate`, `Quantity`

---

## Installation & Setup Instructions

### 1. Clone the Repository
```bash
git clone [https://github.com/pratham05-sudo/Text_2_SQL.git](https://github.com/pratham05-sudo/Text_2_SQL.git)
cd Text_2_SQL

```

### 2. Install Dependencies

Ensure you have Python installed, then install the required packages:

```bash
pip install -r requirements.txt

```

### 3. Initialize the Sample Database

Run the setup script to generate the initial SQLite database file and populate it with the default sample records:

```bash
python sql.py

```

### 4. Configure Environment Variables (Security Step)

To use the Gemini API, you must provide your own API key.

* Create a file named `.env` in the root directory of the project.
* Add your API key inside the file exactly like this:
```text
GOOGLE_API_KEY="your_actual_api_key_here"

```



⚠️ **SECURITY WARNING:** Do not upload your `.env` file to public repositories. Ensure that `.env` is explicitly included in your `.gitignore` file before running any `git push` commands to keep your API credentials secure.

### 5. Run the Application

Start the local development server using Streamlit:

```bash
streamlit run app.py

```

---

## How to Customize the Database or Records

If you want to test the application with your own specific business data or modify the layout, follow these two steps:

### Step 1: Update the Data Setup Script (`sql.py`)

1. Open `sql.py` and modify the `CREATE TABLE IF NOT EXISTS` statements to match your new table names and column layouts.
2. Update the `DROP TABLE IF EXISTS` statements at the top of the script to reflect your new table structures so it safely cleans up old trials.
3. Replace the sample data values in the `INSERT INTO` arrays with your own records.
4. Run `python sql.py` in your terminal to completely regenerate your customized SQLite database file.

### Step 2: Inform the LLM of Your New Schema (`app.py`)

Because the application relies on context mapping, you must tell the model what your new database looks like so it can write accurate queries:

1. Open `app.py` and navigate to the `prompt` definition text block.
2. Update the list of tables and column names to accurately represent your new custom schema.
3. Update the few-shot examples (Inputs and Outputs) inside the prompt template to match your new schema so the LLM clearly understands your query patterns.

---

## Sample Questions to Try (Default Schema)

Once the application interface loads, you can test the default logic using these sample inputs:

* *Basic Filtering:* `List all products that cost more than 100 dollars`
* *Relational Joins:* `What did Marcus Johnson buy?`
* *Aggregations:* `What is the total revenue generated from the Electronics category?`

```

```
