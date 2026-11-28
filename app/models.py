
class Task:
    def __init__(self, title, description, status):
        self.title = title
        self.description = description
        self.status = status


# Create the first task
math_task = Task(
    "Math Homework",
    "Complete exercises 1-10",
    "To Do"
)

# Create the second task
python_task = Task(
    "Python Project",
    "Finish the OOP exercises",
    "To Do"
)

# Update the second task
python_task.status = "Completed"

# Display the tasks
print(math_task.title)
print(math_task.description)
print(math_task.status)

print(python_task.title)
print(python_task.description)
print(python_task.status)

task = [math_task, python_task]

for task in task: 
    print(task.title)

    