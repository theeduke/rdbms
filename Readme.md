# Simple RDBMS — Python Project

A **minimal relational database management system (RDBMS)** implemented in Python, featuring:

- Strongly typed schemas
- Primary, Unique, and Foreign Key constraints
- `ON UPDATE` / `ON DELETE` **RESTRICT & CASCADE**
- Immutable rows
- SQL-like query interface
- Interactive REPL
- Flask web application demonstrating CRUD

---

## ✨ Features

### Core Database Engine

- Table schemas with strict datatypes:
    - `INT`
    - `FLOAT`
    - `TEXT`
    - `BOOLEAN`
- Immutable row model
- Constraint support:
    - Primary Key
    - Unique
    - Foreign Key
        - `ON UPDATE RESTRICT | CASCADE`
        - `ON DELETE RESTRICT | CASCADE`
- Full CRUD:
    - `INSERT`
    - `SELECT`
    - `UPDATE`
    - `DELETE`
- Referential integrity enforced at execution time

### Query Layer

- SQL-like syntax
- Minimal parser → AST → executor pipeline
- Supported statements:
    - `CREATE TABLE`
    - `INSERT`
    - `SELECT`
    - `UPDATE`
    - `DELETE`

### Interfaces

- **REPL** for interactive use
- **Flask Web App** demonstrating CRUD over HTTP

### Design Goals

- Clear separation of concerns
- No implicit type coercion
- Deterministic behavior
- In-memory execution (no persistence yet)

---

## 📁 Project Structure

```
project/
├── core/
│   ├── datatypes/
│   ├── schema/
│   ├── validation/
│   ├── table/
│   │   ├── row.py
│   │   └── table.py
│   ├── query/
│   │   ├── parser.py
│   │   ├── ast.py
│   │   └── executor.py
│   └── engine.py
│
├── repl/
│   └── repl.py
│
├── webapp/
│   └── app.py
│
├── main.py
├── requirements.txt
└── README.md

```

---

## 🧠 Architecture Overview

| Layer | Responsibility |
| --- | --- |
| Datatypes | Validate individual values |
| Schema | Table structure & constraints |
| Validation | Row & constraint validation |
| Row | Immutable data tuples |
| Table | Enforces constraints, CRUD |
| Query | Parse → AST → Execute |
| Engine | Table registry & orchestration |
| REPL | Interactive CLI |
| Web App | HTTP CRUD demo |

---

## 🚀 Getting Started

### 1️⃣ Setup Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt

```

`requirements.txt` contains:

```
flask

```

---

## 🖥️ Running the REPL

The REPL allows interactive SQL-like commands.

```bash
python main.py

```

### Example REPL Session

```
rdbms> CREATE TABLE users (id INT, name TEXT)
Table 'users' created

rdbms> INSERT INTO users (id, name) VALUES (1, "Alice")
OK

rdbms> SELECT * FROM users
{'id': 1, 'name': 'Alice'}
(1 rows)

rdbms> UPDATE users SET name="Bob" WHERE id=1
1

rdbms> DELETE FROM users WHERE id=1
1

```

Exit with:

```
exit

```

---

## 🌐 Running the Web App

The Flask app demonstrates CRUD using the same database engine.

```bash
python webapp/app.py

```

App runs at:

```
http://127.0.0.1:5000

```

### Available Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/users` | List users |
| POST | `/users` | Create user |
| PUT | `/users/<id>` | Update user |
| DELETE | `/users/<id>` | Delete user |

### Example Request

```bash
curl -X POST http://127.0.0.1:5000/users \
  -H "Content-Type: application/json" \
  -d '{"id":1,"name":"Alice"}'

```

---

## 🧪 Supported SQL (Current)

```sql
CREATE TABLE users (id INT, name TEXT);
INSERT INTO users (id, name) VALUES (1, "Alice");
SELECT * FROM users;
SELECT * FROM users WHERE id = 1;
UPDATE users SET name = "Bob" WHERE id = 1;
DELETE FROM users WHERE id = 1;

```

---

## 🚧 Intentional Limitations

- In-memory only (no disk persistence)
- No indexing
- No joins
- No transactions
- No SQL planner or optimizer

These were intentionally excluded to focus on **correct relational semantics**.

---

## 🔮 Future Extensions

- Disk-backed storage
- Indexes (B-Tree / Hash)
- Joins
- Transactions
- `SET NULL` / `SET DEFAULT`
- Query planner & optimizer

---

## 🎓 What This Project Demonstrates

- Understanding of relational database internals
- Proper separation of schema, validation, and execution
- Correct enforcement of constraints
- Clean, extensible architecture
- Ability to build non-trivial systems from first principles

## Languages, Tools, and AI Used

This project was built using the following languages and tools:

### Programming Languages
- **Python 3.11+**

### Project Planning
- **Notion**

### Libraries / Frameworks
- **Flask** (for the web interface)
- Any other third-party libraries listed in `requirements.txt`

### Development Tools
- **venv** (Python virtual environment)
- **VS Code** (or any other code editor)

### AI Assistance
Some code and explanations were generated with the help of **OpenAI’s ChatGPT**.  
The AI was used to help design, refactor, and debug components such as:

- SQL parser and AST design
- Table schema validation
- REPL interface

### Credits
- Core design and architecture were implemented by the developer.
- AI-assisted code suggestions were reviewed and modified by the developer.
