"""Reconciliation script

Scans in-memory stores for user/task/project services and reports orphaned tasks or projects.
Run from the project root:
    python scripts\reconcile.py

This script avoids third-party dependencies and uses importlib to load service store modules by path.
"""
from importlib.machinery import SourceFileLoader
from pathlib import Path
import sys
import json

ROOT = Path(__file__).resolve().parents[1]

def load_module(path: Path, name: str):
    loader = SourceFileLoader(name, str(path))
    return loader.load_module()


def main():
    reports = []
    # paths to stores
    user_store_path = ROOT / "user-service" / "app" / "services" / "store.py"
    task_store_path = ROOT / "task-service" / "app" / "services" / "store.py"
    project_store_path = ROOT / "project-service" / "app" / "services" / "store.py"

    modules = {}
    for p, n in [(user_store_path, "user_store"), (task_store_path, "task_store"), (project_store_path, "project_store")]:
        if not p.exists():
            print(f"Warning: {p} not found, skipping")
            modules[n] = None
            continue
        try:
            modules[n] = load_module(p, n)
        except Exception as e:
            print(f"Error loading {p}: {e}")
            modules[n] = None

    user_mod = modules.get("user_store")
    task_mod = modules.get("task_store")
    project_mod = modules.get("project_store")

    users = {}
    if user_mod and hasattr(user_mod, "_USERS"):
        users = {u.get("id"): u for u in user_mod._USERS.values()}

    projects = {}
    if project_mod:
        # project store may expose `store` or a dict
        if hasattr(project_mod, "store"):
            try:
                pstore = project_mod.store
                # try list all projects
                if hasattr(pstore, "_projects"):
                    projects = {pid: p for pid, p in pstore._projects.items()}
            except Exception:
                projects = {}

    tasks = {}
    if task_mod and hasattr(task_mod, "_TASKS"):
        tasks = {tid: t for tid, t in task_mod._TASKS.items()}

    orphan_tasks = []
    for tid, t in tasks.items():
        uid = t.get("user_id")
        pid = t.get("project_id")
        missing_user = uid and uid not in users
        missing_project = pid and pid not in projects
        if missing_user or missing_project:
            orphan_tasks.append({
                "task_id": tid,
                "title": t.get("title"),
                "missing_user": missing_user,
                "missing_project": missing_project,
                "user_id": uid,
                "project_id": pid,
            })

    report = {
        "total_users": len(users),
        "total_projects": len(projects),
        "total_tasks": len(tasks),
        "orphan_tasks": orphan_tasks,
    }

    print(json.dumps(report, default=str, indent=2))


if __name__ == "__main__":
    main()
