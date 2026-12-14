# === Stage 68: Обработка ошибок верхнего уровня ===
# Project: TheaterProps
def handle_theater_props_error(action: str, error: Exception) -> int:
    """Top-level error handler returning a process exit code."""
    if isinstance(error, KeyError):
        print(f"Error: prop '{error.args[0]}' not found in inventory.")
    elif isinstance(error, ValueError):
        print(f"Error: invalid data received for action '{action}'.")
    elif isinstance(error, RuntimeError):
        print(f"Error: cannot perform action '{action}' due to a system state issue.")
    elif isinstance(error, PermissionError):
        print(f"Error: you are not authorized to access '{error.args[0]}'.")
    else:
        print(f"Error: unexpected failure on action '{action}': {error}")
    return 1
