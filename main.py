import typer
from task import Task
from uuid import uuid4
import json
import datetime
from typing import Optional
from typing_extensions import Annotated

FILENAME = "tasks.json"

app = typer.Typer()


def get_curr_tasks():
    with open(FILENAME, "r") as file:
        tasks = json.load(file)
    return tasks


def dump_new_tasks(tasks):
    with open(FILENAME, "w") as file:
        json.dump(tasks, file, indent=4)


def add_record(task: Task):
    tasks = get_curr_tasks()
    new_task = task.describe()
    tasks.append(new_task)

    dump_new_tasks(tasks)


def find_specific_task(id: str, tasks):
    found_task = {}
    for task in tasks:
        if task["id"] == id:
            found_task = task
    return found_task


@app.command()
def add(desc: str):
    unique_id = str(uuid4())
    timestamp = str(
        datetime.datetime.now(datetime.timezone.utc)
        .isoformat(timespec="seconds")
        .replace("+00:00", "Z")
    )
    new_task = Task(id=unique_id, description=desc, created_at=timestamp)
    add_record(new_task)
    print(f"Task added successfully (ID: {str(new_task.id)})")


@app.command()
def update(id: str, desc: str):
    tasks = get_curr_tasks()
    found_task = find_specific_task(tasks=tasks, id=id)
    found_task["description"] = desc
    found_task["updatedAt"] = str(
        datetime.datetime.now(datetime.timezone.utc)
        .isoformat(timespec="seconds")
        .replace("+00:00", "Z")
    )

    dump_new_tasks(tasks)

    print(f"Sucessfully updated task {found_task['id']}")


@app.command()
def delete(id: str):
    tasks = get_curr_tasks()
    found_task = find_specific_task(tasks=tasks, id=id)
    tasks.remove(found_task)
    dump_new_tasks(tasks)
    print(f"Sucessfully deleted task {found_task['description']}")


@app.command()
def mark_in_progress(id: str):
    tasks = get_curr_tasks()
    found_task = find_specific_task(tasks=tasks, id=id)
    found_task["status"] = "in-progress"
    found_task["updatedAt"] = (
        datetime.datetime.now(datetime.timezone.utc)
        .isoformat(timespec="seconds")
        .replace("+00:00", "Z")
    )
    dump_new_tasks(tasks=tasks)


@app.command()
def mark_done(id: str):
    tasks = get_curr_tasks()
    found_task = find_specific_task(tasks=tasks, id=id)
    found_task["status"] = "done"
    found_task["updatedAt"] = (
        datetime.datetime.now(datetime.timezone.utc)
        .isoformat(timespec="seconds")
        .replace("+00:00", "Z")
    )
    dump_new_tasks(tasks=tasks)


@app.command()
def list(filter: Annotated[Optional[str], typer.Argument()] = None):
    tasks = get_curr_tasks()
    if filter is None:
        print(json.dumps(tasks, indent=4))
    else:
        filtered_tasks = []
        for task in tasks:
            if task["status"] == filter:
                filtered_tasks.append(task)
        print(json.dumps(filtered_tasks, indent=4))


if __name__ == "__main__":
    app()
