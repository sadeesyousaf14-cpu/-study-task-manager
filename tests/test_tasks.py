
from fastapi.testclient import TestClient
from app.main import app
import app.main as main

client = TestClient(app)


# Test basic Python function
def add_numbers(a, b):
    return a + b


def test_add_numbers():
    result = add_numbers(5, 3)
    assert result == 8


# GET: Test retrieving tasks
def test_get_tasks():
    response = client.get("/tasks")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# POST: Test creating a task
def test_create_task(monkeypatch):
    monkeypatch.setattr(main, "tasks", [])
    monkeypatch.setattr(main, "save_tasks", lambda tasks: None)

    new_task = {
        "title": "Learn Pytest",
        "status": "To Do"
    }

    response = client.post("/tasks", json=new_task)

    assert response.status_code == 201
    assert response.json()["title"] == "Learn Pytest"
    assert response.json()["status"] == "To Do"
    assert response.json()["id"] == 1


# PUT: Test updating a task
def test_update_task(monkeypatch):
    test_tasks = [
        {
            "id": 1,
            "title": "Learn Python",
            "status": "To Do"
        }
    ]

    monkeypatch.setattr(main, "tasks", test_tasks)
    monkeypatch.setattr(main, "save_tasks", lambda tasks: None)

    updated_task = {
        "title": "Learn Python",
        "status": "Completed"
    }

    response = client.put("/tasks/1", json=updated_task)

    assert response.status_code == 200
    assert response.json()["title"] == "Learn Python"
    assert response.json()["status"] == "Completed"


# DELETE: Test deleting a task
def test_delete_task(monkeypatch):
    test_tasks = [
        {
            "id": 1,
            "title": "Learn Python",
            "status": "To Do"
        }
    ]

    monkeypatch.setattr(main, "tasks", test_tasks)
    monkeypatch.setattr(main, "save_tasks", lambda tasks: None)

    response = client.delete("/tasks/1")

    assert response.status_code == 200
    assert response.json()["task"]["title"] == "Learn Python"
    assert response.json()["task"]["status"] == "To Do"
    assert response.json()["task"]["id"] == 1

    assert test_tasks == []


def test_delete_missing_task(monkeypatch):
    # Use an empty test list
    monkeypatch.setattr(main, "tasks", [])

    # Try to delete a task that does not exist
    response = client.delete("/tasks/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"

