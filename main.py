import argparse
from rich import print
from tabulate import tabulate
from Classes.user import User
from Classes.project import Project
from Classes.task import Task
from utils.storage import load_data, save_data


def main():
    users = load_data()

    parser = argparse.ArgumentParser(description="Project Management CLI Tool")
    subparsers = parser.add_subparsers(dest="command")

    # Add user
    add_user = subparsers.add_parser("add-user")
    add_user.add_argument("--name", required=True)
    add_user.add_argument("--email", required=True)

    # Add project
    add_project = subparsers.add_parser("add-project")
    add_project.add_argument("--user", required=True)
    add_project.add_argument("--title", required=True)
    add_project.add_argument("--description", required=True)
    add_project.add_argument("--due_date", required=False)
    
    # Add task
    add_task = subparsers.add_parser("add-task")
    add_task.add_argument("--project", required=True)
    add_task.add_argument("--title", required=True)

    # Complete task
    complete_task = subparsers.add_parser("complete-task")
    complete_task.add_argument("--project", required=True)
    complete_task.add_argument("--title", required=True)

    # List users
    subparsers.add_parser("list-users")

    args = parser.parse_args()

    if args.command == "add-user":
        users.append(User(args.name, args.email))
        save_data(users)
        print("[green]User added successfully[/green]")

    elif args.command == "add-project":
        for user in users:
            if user.name == args.user:
                user.add_project(Project(args.title))
                save_data(users)
                print("[green]Project added[/green]")
                return
        print("[red]User not found[/red]")

    elif args.command == "add-task":
        for user in users:
            project = user.get_project(args.project)
            if project:
                project.add_task(Task(args.title))
                save_data(users)
                print("[green]Task added[/green]")
                return
        print("[red]Project not found[/red]")

    elif args.command == "complete-task":
        for user in users:
            project = user.get_project(args.project)
            if project:
                task = project.get_task(args.title)
                if task:
                    task.complete()
                    save_data(users)
                    print("[green]Task completed[/green]")
                    return
        print("[red]Task not found[/red]")
    
    elif args.command == "list-users":
        table = [[u.name, u.email, len(u.projects)] for u in users]
        print(tabulate(table, headers=["Name", "Email", "Projects"]))
    
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()