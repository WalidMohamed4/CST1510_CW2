# CST11510-CourseWork-2
This is a Streamlit web application built around the public repositories of the `python` GitHub organisation. It downloads the data, keeps it in a SQLite database, and lets registered users log in to search and sort it.

**Live app:** https://cst1510cw2-3lwiy9ptx7jpvaqsdh76xi.streamlit.app/

I made it for CST1510 (Programming for Data Communication and Networks) over Weeks 8 to 12.

# Features
- Downloads live data from the GitHub REST API and saves it as a tidy CSV file (99 rows, 8 columns)
- Account registration and login, with passwords kept only as bcrypt hashes
- A SQLite database holding both the users and the repository records
- A login-protected Data page with search, sorting and a stars range slider
- Parameterised SQL queries, which stop SQL injection

# Technologies
- Python 3
- requests and pandas
- SQLite (sqlite3)
- bcrypt
- Streamlit

# Installation
1. Download the project:

   git clone https://github.com/WalidMohamed4/CST1510_CW2.git
   cd CST1510_CW2

2. Install the required packages:

   python3 -m pip install -r requirements.txt

# How to run

1. Download the data (this creates `DATA/raw.csv`):

   python3 fetch_data.py

2. Create the database from the CSV file:

   python3 load_data.py

3. Launch the app:

   streamlit run Main.py

4. Go to http://localhost:8501, create an account, log in, and choose **Data** in the sidebar.

To test the data file, run `python3 check_data.py`. All six checks should show PASS.

# Project structure
CST1510_CW2/
Main.py            Home page with Log in and Register tabs
pages/
1_Data.py      Data page with search, sort and stars filter
app_model/
db.py          Connects to the SQLite database
schema.py      Creates the users table
users.py       Password hashing, registration and login
records.py     Read, search, add, edit and delete records
session.py     Tracks who is logged in and protects pages
fetch_data.py      Requests the API data and saves DATA/raw.csv
load_data.py       Copies raw.csv into the database
check_data.py      Tests the CSV against six rules
DATA/              Holds raw.csv (the database is not committed)

# Security

- The app never saves a password. Only the bcrypt hash is stored.
- `DATA/app.db` is listed in `.gitignore`, so it is never pushed to GitHub.
- A wrong username and a wrong password give the same error message.

# Limitations and future work

- I plan to add a Dashboard page with charts, and a Manage page for adding, editing and deleting records.
- The Week 12 AI assistant has not been built yet.
- Every user has a role, but nothing checks it yet.

# Author

Waleed Salah, CST1510, Coursework 2