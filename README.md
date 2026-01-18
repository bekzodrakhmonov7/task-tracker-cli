https://roadmap.sh/projects/task-tracker
# Task Tracker CLI

A simple, robust command-line interface (CLI) for tracking tasks, built with Python and [Typer](https://typer.tiangolo.com/). This tool allows you to add, update, delete, and list tasks with status tracking, saving everything locally to a JSON file.

## 🚀 Installation

1.  **Clone the repository (or download the files):**
    ```bash
    git clone https://github.com/bekzodrakhmonov7/task-tracker-cli.git
    cd task-tracker-cli
    ```

2.  **Create a Virtual Environment (Optional but Recommended):**
    ```bash
    python -m venv .venv
    
    # Windows:
    .venv\Scripts\activate
    
    # Mac/Linux:
    source .venv/bin/activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

---

## 💻 Usage

Run the script using `python main.py` followed by the command you want to execute.

### 1. Add a New Task
Creates a new task with a unique ID and "todo" status.
```bash
python main.py add "Buy groceries"
```

### 2. List Tasks
View all tasks or filter them by status (`todo`, `in-progress`, `done`).

**View all tasks:**
```bash
python main.py list
```

**Filter by status**
```bash
python main.py list done
python main.py list in-progress
python main.py list todo
```

### 3. Update the Task
Modify the description of an existing task. You will need the Task ID

```bash
python main.py update <TASK_ID> "Buy groceries and cook dinner"
```

### 4. Delete a Task
Permanently remove a task from the list.

```bash
python main.py delete <TASK_ID>
```

### 5. Mark Task Status
Change the status of a task using its ID.

**Mark as In Progress:**

```bash
python main.py mark-in-progress <TASK_ID>
```

**Mark as Done:**

```bash
python main.py mark-done <TASK_ID>
```


