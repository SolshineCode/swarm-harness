"""Shortest task first. Copy this file to try another way of ordering or running work (README, "Adding a method")."""


def order(tasks, board):
    """Task ids, best first. `tasks` arrive in the built-in order, so ties keep it."""
    return [t["id"] for t in sorted(tasks, key=lambda t: t["hours"])]


def advice(task, board):
    """One or two sentences shown to the agent that starts the task, or None."""
    return None
