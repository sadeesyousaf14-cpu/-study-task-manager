
# Study Task Manager

A simple full-stack web application for managing study tasks.

## Features

- Create new tasks
- View existing tasks
- Update tasks
- Delete tasks
- Store tasks locally using JSON

## Technologies

- Python
- FastAPI
- HTML
- CSS
- JavaScript
- Pytest


## Installation

1. Clone the repository and open the project directory.
2. Create a Python virtual environment:

```powershell
python -m venv .venv
```

3. Install the required dependencies (Windows):

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run the Application

Start the FastAPI development server:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Open the application in your browser:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

## Testing

Install Pytest:

```powershell
.\.venv\Scripts\python.exe -m pip install pytest
```

Run the automated tests:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

