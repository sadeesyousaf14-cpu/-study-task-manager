# Study Task Manager

A web app for keeping study tasks in one place. The task list shows what is still open and what has been completed.

## Features

- Create and view study tasks
- Mark tasks as complete
- Delete tasks
- Save tasks locally in a JSON file

## Technologies

- Python and FastAPI
- HTML, CSS, and JavaScript
- pytest for automated testing

## Installation

Clone the repository and open the project folder. In Windows PowerShell, create a virtual environment and install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run the App

Start the development server:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Open the [app](http://127.0.0.1:8000) in your browser. You can also open the [interactive API documentation](http://127.0.0.1:8000/docs).

## Usage

1. Enter a task in the **Task Title** field and click **Add Task**.
2. Click **Complete** to mark the task as done.
3. Click **Delete** to remove the task.

The app creates the `data` folder when it first saves a task. Tasks are stored in `data/tasks.json`.

## Testing

Install the test dependencies and run the tests from the project folder:

```powershell
.\.venv\Scripts\python.exe -m pip install pytest httpx2
.\.venv\Scripts\python.exe -m pytest -q
```

## AI Assistance

### Project Code

I first tried to write parts of the app myself. When I got stuck, I often asked ChatGPT to correct my code or generate a solution. ChatGPT generated a substantial portion of the code used in this project, and I typed many of its suggested solutions into the app. I did not track AI use file by file, so I cannot reliably identify every line based on a ChatGPT suggestion.

I also used ChatGPT to learn about Python classes, objects, and `__init__`, get started with FastAPI, and understand installation and terminal commands.

One change I can identify is in `app/storage.py`. ChatGPT helped diagnose why the first task could not be saved in a fresh copy of the project. It suggested creating the missing `data` folder before saving, and I applied that change.

### Presentation

I tried Gamma for an initial layout and used Claude to generate a slide draft. ChatGPT helped me review and refine the wording. I moved the content into the official ReDI template and added a screenshot of my running app.

