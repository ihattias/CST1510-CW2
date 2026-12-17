# Premier League Statistics Dashboard

A Python web application for exploring Premier League player
statistics and managing personal favourite players.

## About

This application allows football fans to explore player statistics
from the 2024/25 Premier League season. Users can filter players
by club, view goals and assists, and save their favourite players
with personal notes.

The application uses an external CSV dataset containing 562
player records and provides an interactive dashboard using
Streamlit.

## Features

- User registration and login.
- Secure password hashing using bcrypt.
- Protected dashboard using Streamlit session state.
- Football player statistics and club filtering.
- Top 10 goalscorer chart.
- Individual player analysis and goal contributions.
- Add, view, update and delete favourite players.
- SQLite database storage.
- Input validation and error handling.
- 15 automated tests using pytest.

## Tech Stack

| Area | Technology |
|---|---|
| Programming language | Python 3.14 |
| Web application | Streamlit |
| Database | SQLite |
| Security | bcrypt |
| Data processing | pandas |
| Testing | pytest |
| Version control | Git and GitHub |

## Getting Started

### Prerequisites

- Python 3.14
- Git

### Installation

Download or clone this GitHub repository and open the
CST1510-CW2 folder in Visual Studio Code.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

For macOS or Linux:

```bash
source .venv/bin/activate
```

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

### Running the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

http://localhost:8501

The SQLite database is automatically created when the application
starts. The football dataset is included in the repository.

### Configuration

No external API keys are required to run this application.

## Usage

1. Register a new account.
2. Log in using your username and password.
3. Explore the football statistics dashboard.
4. Filter players by club.
5. View goals, assists and goalscorer charts.
6. Select a player to view individual statistics.
7. Add players to your favourites with personal notes.
8. Update or delete saved favourite players.
9. Use the logout button to exit your account.

## Application Screenshots

### Main Dashboard
![Dashboard](Docs/screenshot-dashboard.png)

### Statistics and Visualisation
![Statistics](Docs/screenshot-Statistics.png)

### Individual Player Analysis
![Player Analysis](Docs/screenshot-PlayerAnalysis.png)

### Favourite Players
![Favourite Players](Docs/screenshot-FavoritePlayer.png)

### Login and Registration
![Login](Docs/screenshot-LoginDasboard.png)

### Club Filtering
![Club Filtering](Docs/screenshot-filter.png)

### Automated Testing
![Test Results](Docs/screenshot-tests.png)
## Project Structure

```text
CST1510-CW2/
├── app.py
├── auth.py
├── database.py
├── players.py
├── players.csv
├── test_app.py
├── requirements.txt
├── .gitignore
├── docs/
│   └── screenshot-dashboard.png
└── README.md
```

| File | Purpose |
|---|---|
| app.py | Main Streamlit application and user interface |
| auth.py | Registration, login and password security |
| database.py | Database connection and CRUD operations |
| players.py | Data cleaning and Player class |
| players.csv | External football dataset |
| test_app.py | Automated application tests |
| requirements.txt | Required Python libraries |
| .gitignore | Excludes local and sensitive files |
| README.md | Project documentation and instructions |

The football.db file is generated locally and is excluded
from the GitHub repository.

## Security

- Passwords are hashed and salted using bcrypt.
- Plain-text user passwords are not stored in the database.
- Parameterised SQL queries help prevent SQL injection.
- Session state protects the dashboard from logged-out users.
- Registration details are validated before creating accounts.
- Users can only access and modify their own favourite records
  through the application.
- Local database and configuration files are excluded using
  .gitignore.

## Testing

The application includes 15 automated tests covering:

- Data loading and cleaning.
- Missing file handling.
- Classes and objects.
- Password hashing and verification.
- Registration and login.
- Invalid user input.
- Database CRUD operations.
- User isolation.

Run the tests using:

```bash
python -m pytest -v
```

### Test Results

| Result | Number |
|---|---:|
| Total automated tests | 15 |
| Passed | 15 |
| Failed | 0 |
| Success rate | 100% |

All 15 automated tests passed during development.

A temporary database is used for database tests to avoid
modifying existing user accounts and favourite players.

## Known Limitations

- The dataset contains statistics from the 2024/25 season
  rather than live football statistics.
- Duplicate favourite player entries are currently permitted.
- The application runs locally and has not been deployed online.

## Author

**Isaac Hayim Attias Bentolila**

- Student ID: M01121667
- Programme: BSc Information Technology
- Module: CST1510 - Software Development Project
- Assessment: Coursework 2
- University: Middlesex University
- Academic Year: 2026/27

## Acknowledgements

### Dataset

Premier League 2024/25 Player Statistics:

https://github.com/AhmeddGaballah/premier_league_24_25_player_stats

### Libraries

- Python: https://www.python.org/
- Streamlit: https://docs.streamlit.io/
- pandas: https://pandas.pydata.org/
- bcrypt: https://pypi.org/project/bcrypt/
- pytest: https://docs.pytest.org/
- SQLite: https://www.sqlite.org/

### Generative AI

ChatGPT was used for project planning, code generation and
implementation assistance, debugging, explanations, automated
test generation and documentation assistance.

The application was implemented and tested locally throughout
the coursework development process.