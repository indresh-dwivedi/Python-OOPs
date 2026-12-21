from store import add_task
from interface import display, display_tasks

tasks = []

title = input("Enter your task: ")

task = add_task(tasks, title)

display_tasks(tasks)
display(title)
