<div align="center">

# COVID Insights

A Streamlit application for collecting, managing and visualising COVID-19 statistics from countries around the world, with an AI-powered assistant.

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

</div>

## About

COVID Insights allows users to explore and compare COVID-19 statistics from around the world. It is designed for researchers, students, doctors, scientists and anyone interested in understanding the global impact of the pandemic.

The application retrieves country-level data from the disease.sh API, then cleans and stores the records for use in the dashboard, data table and record-management features.

## Features

- **User authentication:** Register and log in with bcrypt-protected passwords.
- **COVID-19 data:** Retrieve, clean and store country-level cases, deaths, recoveries and testing figures.
- **Dashboard:** Filter data and explore summary statistics and charts.
- **Data page:** Search, filter and sort COVID-19 records in an interactive table.
- **Record management:** Add, edit and delete stored records.
- **AI assistant:** Ask dataset-related questions and maintain chat context during a session.

## Tech Stack

- Python
- Streamlit
- Pandas
- SQLite
- Requests
- Matplotlib
- bcrypt
- OpenAI
- Pytest

## Getting Started

### Prerequisites

- Python 3.11 or newer
- Git

### 1. Clone the repository

```bash
git clone https://github.com/manahil366/CST1510_CW2.git
cd CST1510_CW2
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Prepare the data and database

```bash
python fetch_data.py
python load_data.py
```

### 5. Run the application

```bash
streamlit run main.py
```

## Application Screenshots

### Login Page
![Login Page](Screenshots/screenshot%201%20LOGIN.png)

### Data Page
![Data Page](Screenshots/screenshot%202%20DATA.png)

### Dashboard
![Dashboard](Screenshots/screenshot%203%20DASHBOARD.png)

### Manage Records
![Manage Records](Screenshots/screenshot%204%20MANAGE.png)

### Ask AI
![Ask AI](Screenshots/screenshot%205%20ASK%20AI.png)

## Configuration

To use the AI assistant, add an API key to `.streamlit/secrets.toml`:

```toml
AI_API_KEY = "your-key-here"
```

Keep this file private and never upload it to GitHub. An example configuration is available at [`.streamlit/secrets.toml.example`](.streamlit/secrets.toml.example).

## Usage

1. Register and log in to access the application.
2. Open the **Data** page to view, filter, search and sort COVID-19 records.
3. Open the **Dashboard** to explore statistics and visualisations.
4. Use **Manage** to add, edit or delete records.
5. Open **Ask AI** to ask questions about the COVID-19 dataset.

## Project Structure

```text
CST1510_CW2/
├── main.py
├── fetch_data.py
├── load_data.py
├── requirements.txt
├── README.md
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_Ask_AI.py
├── app_model/
│   ├── __init__.py
│   ├── db.py
│   ├── schema.py
│   ├── users.py
│   ├── records.py
│   ├── session.py
│   └── ai.py
├── tests/
│   └── test_project.py
└── DATA/
    └── raw.csv
```

## Security

- Passwords are hashed using bcrypt rather than stored as plain text.
- SQL queries use parameterised statements to prevent SQL injection.
- API keys are stored in environment variables or `.streamlit/secrets.toml`.
- The actual secrets file is excluded from GitHub using `.gitignore`.
- Protected pages check the user's login session before allowing access.

## Deployment

To deploy on Streamlit Community Cloud:

1. Push the repository to GitHub.
2. Create an app at [share.streamlit.io](https://share.streamlit.io) and select `main.py`.
3. Add `AI_API_KEY` to **Settings → Secrets**.

## Author

**Manahil Shaheen** · M01143680 · [GitHub](https://github.com/manahil366)

Built for CST1510, Middlesex University.

## Acknowledgements

- **Data:** [disease.sh](https://disease.sh/)
- **Libraries:** Pandas, Matplotlib, bcrypt, Streamlit, Requests and OpenAI.
- **Generative AI:** Used for troubleshooting and development support.
