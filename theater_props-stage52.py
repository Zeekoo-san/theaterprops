# === Stage 52: Алиасы команд ===
# Project: TheaterProps
ALIASES = {
    "add": "add_item",
    "item": "add_item",
    "scene": "add_scene",
    "sc": "add_scene",
    "give": "issue_item",
    "iss": "issue_item",
    "take": "return_item",
    "ret": "return_item",
    "list": "list_items",
    "ls": "list_items",
    "status": "list_items",
    "show": "list_items",
    "help": "show_help",
    "h": "show_help",
}

HELP_TEXT = """
Theater Props commands:
  add <name> <category> <location>   - add a new prop
  scene <name>                        - create a new scene
  give <prop> <scene>                 - issue a prop to a scene
  take <prop> [scene]                 - return a prop to storage
  list [category]                     - show all props or a category
  status <prop>                       - show a prop's details
  help                                - show this help
"""


def normalize_command(text):
    stripped = text.strip().lower()
    if stripped in ALIASES:
        return ALIASES[stripped]
    return stripped


def parse_command(raw):
    tokens = raw.strip().split()
    if not tokens:
        return None
    command = normalize_command(tokens[0])
    if command == "help":
        return command, HELP_TEXT
    if command in ("add_item", "add"):
        return command, tokens[1:]
    if command in ("add_scene", "scene"):
        return command, tokens[1:]
    if command in ("issue_item", "give"):
        return command, tokens[1:]
    if command in ("return_item", "take"):
        return command, tokens[1:]
    if command in ("list_items", "list", "status", "show"):
        return command, tokens[1:]
    return command, tokens[1:]


def build_parser():
    from argparse import ArgumentParser
    parser = ArgumentParser(description="Theater Props Manager")
    parser.add_argument("command", nargs="?", default="help",
                        help="command or alias to run")
    parser.add_argument("args", nargs="*", default=[],
                        help="arguments for the command")
    return parser


def dispatch(raw):
    if not raw:
        return None
    tokens = raw.strip().split()
    if not tokens:
        return None
    command = normalize_command(tokens[0])
    args = tokens[1:]
    return command, args


def run(raw):
    command, args = dispatch(raw)
    if command is None:
        return None
    if command == "show_help":
        print(HELP_TEXT)
    elif command == "add_item":
        return args
    elif command == "add_scene":
        return args
    elif command == "issue_item":
        return args
    elif command == "return_item":
        return args
    elif command in ("list_items", "status"):
        return args
    return None
