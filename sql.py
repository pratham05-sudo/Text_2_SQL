import sqlite3

## Creating the SQLite database and tables and inserting sample data for testing
def create_database():
    # Connect to SQLite database (this creates the file if it doesn't exist)
    connection = sqlite3.connect('sales_master.db')
    
    # Create a cursor object
    cursor = connection.cursor()
    
    cursor.execute('DROP TABLE IF EXISTS Orders')
    cursor.execute('DROP TABLE IF EXISTS Products')
    cursor.execute('DROP TABLE IF EXISTS Customers')
    print("Old tables dropped. Cleaning database...")

    # 1. Create Customers Table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Customers (
        CustomerID INTEGER PRIMARY KEY AUTOINCREMENT,
        FullName VARCHAR(100) NOT NULL,
        Country VARCHAR(50),
        JoinDate DATE
    )
    ''')

    # 2. Create Products Table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Products (
        ProductID INTEGER PRIMARY KEY AUTOINCREMENT,
        ProductName VARCHAR(100) NOT NULL,
        Category VARCHAR(50),
        Price DECIMAL(10, 2)
    )
    ''')

    # 3. Create Orders Table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Orders (
        OrderID INTEGER PRIMARY KEY AUTOINCREMENT,
        CustomerID INTEGER,
        ProductID INTEGER,
        OrderDate DATE,
        Quantity INTEGER,
        FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID),
        FOREIGN KEY (ProductID) REFERENCES Products(ProductID)
    )
    ''')

    # --- Insert Sample Data ---
    
    customers_data = [
        ('Elena Rodriguez', 'Spain', '2023-01-15'),
        ('Marcus Johnson', 'USA', '2023-03-22'),
        ('Aisha Khan', 'UK', '2023-06-10'),
        ('Chen Wei', 'Singapore', '2023-08-05')
    ]
    cursor.executemany('INSERT INTO Customers (FullName, Country, JoinDate) VALUES (?, ?, ?)', customers_data)

    products_data = [
        ('Wireless Headphones', 'Electronics', 120.50),
        ('Ergonomic Office Chair', 'Furniture', 250.00),
        ('Mechanical Keyboard', 'Electronics', 145.99),
        ('Stainless Steel Water Bottle', 'Accessories', 25.00),
        ('Standing Desk', 'Furniture', 450.00)
    ]
    cursor.executemany('INSERT INTO Products (ProductName, Category, Price) VALUES (?, ?, ?)', products_data)

    orders_data = [
        (1, 1, '2023-09-01', 2),  # Elena bought 2 Headphones
        (2, 5, '2023-09-03', 1),  # Marcus bought 1 Standing Desk
        (2, 2, '2023-09-03', 1),  # Marcus bought 1 Office Chair
        (3, 4, '2023-09-10', 3),  # Aisha bought 3 Water Bottles
        (4, 3, '2023-09-15', 1),  # Chen bought 1 Keyboard
        (1, 4, '2023-09-18', 1)   # Elena bought 1 Water Bottle
    ]
    cursor.executemany('INSERT INTO Orders (CustomerID, ProductID, OrderDate, Quantity) VALUES (?, ?, ?, ?)', orders_data)

    customers_data = cursor.execute('''SELECT * from Customers''').fetchall()
    products_data = cursor.execute('''SELECT * from Products''').fetchall()
    orders_data = cursor.execute('''SELECT * from Orders''').fetchall()
    
    # Commit the transactions and close the connection
    connection.commit()
    print("Database 'sales_master.db' created and populated successfully!")
    connection.close()
    
    
if __name__ == "__main__":
    create_database()
    