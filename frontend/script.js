
const API_URL = "/tasks";

const taskList = document.getElementById("task-list");
const taskForm = document.getElementById("task-form");
const titleInput = document.getElementById("title");

// GET: Load all tasks from FastAPI
async function loadTasks() {
    try {
        const response = await fetch(API_URL);

        if (!response.ok) {
            throw new Error("Failed to load tasks");
        }

        const tasks = await response.json();
        taskList.innerHTML = "";

        tasks.forEach(task => {
            const listItem = document.createElement("li");

            const taskText = document.createElement("span");
            taskText.textContent = `${task.title} - ${task.status} `;

            // Button to mark a task as completed
            const completeButton = document.createElement("button");
            completeButton.textContent = "Complete";
            completeButton.addEventListener("click", () => {
                updateTask(task);
            });

            // Button to delete a task
            const deleteButton = document.createElement("button");
            deleteButton.textContent = "Delete";
            deleteButton.addEventListener("click", () => {
                deleteTask(task.id);
            });

            listItem.appendChild(taskText);
            listItem.appendChild(completeButton);
            listItem.appendChild(deleteButton);
            taskList.appendChild(listItem);
        });

    } catch (error) {
        console.error("Error loading tasks:", error);
    }
}

// POST: Create a new task
taskForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const newTask = {
        title: titleInput.value.trim(),
        status: "To Do"
    };

    if (!newTask.title) {
        return;
    }

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(newTask)
        });

        if (!response.ok) {
            throw new Error("Failed to create task");
        }

        titleInput.value = "";
        await loadTasks();

    } catch (error) {
        console.error("Error creating task:", error);
    }
});

// PUT: Mark a task as completed
async function updateTask(task) {
    try {
        const response = await fetch(`${API_URL}/${task.id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                title: task.title,
                status: "Completed"
            })
        });

        if (!response.ok) {
            throw new Error("Failed to update task");
        }

        await loadTasks();

    } catch (error) {
        console.error("Error updating task:", error);
    }
}

// DELETE: Remove a task
async function deleteTask(taskId) {
    try {
        const response = await fetch(`${API_URL}/${taskId}`, {
            method: "DELETE"
        });

        if (!response.ok) {
            throw new Error("Failed to delete task");
        }

        await loadTasks();

    } catch (error) {
        console.error("Error deleting task:", error);
    }
}

// Load tasks when the page opens
loadTasks();

