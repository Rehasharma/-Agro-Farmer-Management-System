# Agro Farmer Based Management System

A beginner-friendly farmer information management application built with **Python, Flask, SQLite and SQL**.

## Features
- Add farmer records
- View all registered farmers
- Edit existing farmer details
- Delete farmer records
- Store name, phone number, village, land size and main crop
- SQLite database created automatically when the app starts

## Project structure
```text
agro-farmer-management-system/
├── app.py
├── database.py
├── schema.sql
├── requirements.txt
├── .gitignore
├── README.md
├── farmers.db              # created automatically; not uploaded to GitHub
├── static/
│   └── style.css
└── templates/
    ├── base.html
    ├── index.html
    ├── add_farmer.html
    └── edit_farmer.html
```

## Run locally

1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (recommended):

   **Windows**
   ```bash
   py -m venv .venv
   .venv\Scripts\activate
   ```

4. Install the dependency:
   ```bash
   pip install -r requirements.txt
   ```

5. Start the application:
   ```bash
   python app.py
   ```

6. Open http://127.0.0.1:5000 in your browser.

The SQLite database file (`farmers.db`) and its table are created automatically.

## Database
The `farmers` table is defined in `database.py` and documented in `schema.sql`.
The SQL examples in `schema.sql` demonstrate retrieving records, filtering by crop,
and grouping farmers by village.

## Notes
- This is a learning/demo project, not a production-ready system.
- Before public deployment, replace the Flask secret key, turn off debug mode,
  add authentication and authorization, and apply stronger input validation.
- Use sample or consented data only. Do not publish real farmers' personal details.
