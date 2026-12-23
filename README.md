# 🛒 End-to-End E-Commerce ETL Pipeline

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Transformation-150458?logo=pandas&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?logo=sqlalchemy&logoColor=white)
![Status](https://img.shields.io/badge/Project-Completed-success)

An end-to-end **Extract, Transform, Load (ETL) data engineering project** that collects e-commerce data from the [Fake Store API](https://fakestoreapi.com), transforms raw JSON responses into structured datasets using Python and pandas, and loads the processed data into a PostgreSQL database for analytical querying.

The project demonstrates fundamental data engineering concepts, including REST API integration, data extraction, JSON normalization, data cleaning, relational data modeling, database loading, and secure configuration management.

## 📌 Project Overview

E-commerce applications generate data across multiple entities, including products, customers, and shopping carts.

This project builds a data pipeline that collects these datasets from an external API, transforms them into relational structures, and stores them in PostgreSQL.

The resulting database provides a structured foundation for querying product information, customer details, and shopping cart activity.

### Project Objectives

- Integrate with a REST API to extract structured and semi-structured data.
- Transform nested JSON responses into relational datasets.
- Clean and standardize extracted data using pandas.
- Design relational tables with appropriate relationships.
- Load processed datasets into PostgreSQL.
- Protect sensitive information by excluding user passwords.
- Separate pipeline responsibilities into reusable Python modules.
- Manage database credentials securely using environment variables.

## 🏗️ Pipeline Architecture

The pipeline follows the traditional ETL architecture:

```mermaid
flowchart LR
    A[Fake Store API] --> B[Extract]
    B --> C[Raw JSON Data]
    C --> D[Transform]
    D --> E[Pandas DataFrames]
    E --> F[Data Validation]
    F --> G[Load]
    G --> H[(PostgreSQL)]
    H --> I[SQL Queries and Analysis]
```

### Pipeline Workflow

**1. Extract**

Connects to the Fake Store API and retrieves three datasets:

- Products
- Users
- Shopping carts

**2. Transform**

Uses pandas to process the extracted JSON data.

Transformation operations include:

- Flattening nested JSON objects.
- Selecting relevant columns.
- Renaming columns consistently.
- Handling nested address and name fields.
- Excluding sensitive user password information.
- Structuring cart products into individual records.

**3. Load**

Uses SQLAlchemy to connect to PostgreSQL and load the transformed datasets into relational database tables.

**4. Analyze**

Enables SQL queries across products, users, and carts to explore e-commerce data.

## ✨ Key Features

| Feature | Description |
|---|---|
| REST API Integration | Extracts data from the Fake Store API. |
| JSON Normalization | Converts nested JSON into tabular datasets. |
| Data Transformation | Cleans and structures data using pandas. |
| Relational Data Modeling | Organizes data into related PostgreSQL tables. |
| Secure Configuration | Stores database credentials in environment variables. |
| Sensitive Data Protection | Excludes user passwords from the database. |
| Modular Architecture | Separates extraction, transformation, and loading logic. |
| SQL Analytics | Supports relational queries across datasets. |

## 🗃️ Data Model

The pipeline produces three relational tables.

### 1. Products

Stores information about products available in the e-commerce platform.

| Column | Description |
|---|---|
| product_id | Unique product identifier |
| product_title | Product name |
| product_price | Product price |
| product_category | Product category |
| product_description | Product description |

### 2. Users

Stores customer information while excluding password fields.

| Column | Description |
|---|---|
| user_id | Unique customer identifier |
| username | Customer username |
| firstname | Customer first name |
| lastname | Customer last name |
| user_email | Customer email |
| user_phone_no | Customer phone number |
| city | Customer city |
| street | Customer street |
| home_number | House number |
| zipcode | Postal code |

### 3. Carts

Stores shopping cart information, with one row representing each product included in a cart.

| Column | Description |
|---|---|
| cart_id | Shopping cart identifier |
| user_id | Associated customer identifier |
| date | Cart creation date |
| product_id | Product identifier |
| quantity | Quantity of the product in the cart |

### Table Relationships

- `users.user_id` connects customers to their shopping carts.
- `products.product_id` connects products to cart records.
- A cart can contain multiple products.
- A product can appear in multiple carts.

The intended relationships are:

```mermaid
erDiagram
    USERS ||--o{ CARTS : owns
    PRODUCTS ||--o{ CARTS : contains

    USERS {
        int user_id PK
        string username
        string firstname
        string lastname
        string user_email
    }

    PRODUCTS {
        int product_id PK
        string product_title
        decimal product_price
        string product_category
    }

    CARTS {
        int cart_id
        int user_id FK
        date date
        int product_id FK
        int quantity
    }
```

## 📁 Project Structure

```text
end_to_end_etl-pipeline/
│
├── etl/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

### Module Responsibilities

| File | Responsibility |
|---|---|
| `extract.py` | Connects to the API and retrieves source datasets. |
| `transform.py` | Cleans, normalizes, and structures extracted data. |
| `load.py` | Connects to PostgreSQL and loads transformed data. |
| `main.py` | Coordinates the complete ETL execution. |
| `.env.example` | Provides a template for database configuration. |
| `requirements.txt` | Lists the Python dependencies. |

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| pandas | Data manipulation and transformation |
| Requests | REST API communication |
| PostgreSQL | Relational database storage |
| SQLAlchemy | Database connection and interaction |
| python-dotenv | Environment variable management |
| Git | Version control |

## 🚀 Getting Started

Follow these instructions to run the project locally.

### Prerequisites

Ensure the following tools are installed:

- Python 3
- PostgreSQL
- Git
- pip

### 1. Clone the Repository

```bash
git clone git clone https://github.com/Silo3-D/end_to_end_etl-pipeline.git

cd end_to_end_etl-pipeline
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate.bat
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Database

Create an empty PostgreSQL database.

Copy `.env.example` to `.env` and provide your database credentials.

Example configuration:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=fake_store_db
DB_USER=your_username
DB_PASSWORD=your_password
```

**Security note:** Never commit your `.env` file or expose database credentials in your source code.

### 5. Run the Pipeline

Execute the main pipeline:

```bash
python main.py
```

The pipeline should extract the API datasets, transform the data, and load the resulting tables into PostgreSQL.

## 🔍 Example SQL Queries

Once the data has been successfully loaded, you can run SQL queries to explore the datasets.

### 1. Top 5 Products by Cart Quantity

```sql
SELECT
    p.product_title,
    SUM(c.quantity) AS total_quantity
FROM carts c
JOIN products p
    ON p.product_id = c.product_id
GROUP BY
    p.product_id,
    p.product_title
ORDER BY total_quantity DESC
LIMIT 5;
```

### 2. Total Products by Category

```sql
SELECT
    product_category,
    COUNT(*) AS total_products
FROM products
GROUP BY product_category
ORDER BY total_products DESC;
```

### 3. Number of Carts per Customer

```sql
SELECT
    u.username,
    COUNT(DISTINCT c.cart_id) AS total_carts
FROM users u
JOIN carts c
    ON u.user_id = c.user_id
GROUP BY u.user_id, u.username
ORDER BY total_carts DESC;
```

## 🔐 Data Quality and Security

The pipeline incorporates basic data engineering practices:

- Excludes sensitive password fields from the users dataset.
- Uses environment variables to manage database credentials.
- Separates pipeline components to improve maintainability.
- Structures nested JSON into relational records.
- Uses relational identifiers to connect datasets.

**Future data quality enhancements** will include null-value validation, duplicate detection, schema validation, and referential integrity checks.

## 🛣️ Future Improvements

The following improvements are planned to evolve the project into a more production-oriented data engineering pipeline.

- [ ] **Logging and Monitoring:** Implement structured logging to track pipeline execution and failures.
- [ ] **Error Handling:** Add API retries, connection handling, and exception management.
- [ ] **Data Quality Testing:** Introduce automated validation and data integrity checks.
- [ ] **Unit Testing:** Use pytest to test extraction, transformation, and loading modules.
- [ ] **Incremental Loading:** Replace full table refreshes with incremental data loading.
- [ ] **Pipeline Orchestration:** Integrate Apache Airflow to schedule and manage pipeline execution.
- [ ] **Containerization:** Package the application and PostgreSQL environment using Docker.
- [ ] **CI/CD:** Automate testing and deployment using GitLab CI/CD or GitHub Actions.
- [ ] **Cloud Deployment:** Deploy the pipeline using AWS services.
- [ ] **Data Warehousing:** Extend the architecture with Amazon Redshift for analytical workloads.

## 🎯 Engineering Concepts Demonstrated

This project demonstrates practical knowledge of:

- ETL pipeline development.
- REST API data ingestion.
- Semi-structured JSON processing.
- Python data engineering.
- pandas transformations.
- Relational database design.
- PostgreSQL and SQL.
- Database connectivity using SQLAlchemy.
- Environment-based configuration.
- Modular software development.
- Data security fundamentals.

## 📌 Project Status

**Current status:** Initial ETL implementation.

The core pipeline is designed to extract, transform, and load e-commerce datasets into PostgreSQL.

Additional production-oriented capabilities, including automated testing, monitoring, orchestration, and incremental processing, are planned as future enhancements.

## 👨‍💻 Author

**Mahmud Ibrahim M**

Cloud(AWS) | Data Engineer

[GitHub](https://github.com/Silo3-D) 

---

*Built as a practical Data Engineering portfolio project to demonstrate the fundamentals of developing end-to-end data pipelines.*