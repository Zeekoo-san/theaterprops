# === Stage 51: Справка по командам ===
# Project: TheaterProps
HELP_COMMANDS = {
    "start": {
        "description": "Launch the Theater Props system.",
        "example": "python theater_props.py start"
    },
    "add_item": {
        "description": "Register a new prop in inventory.",
        "example": "python theater_props.py add_item --name 'Wand' --category 'Magic' --storage 'Prop Room A' --condition 'New'"
    },
    "list_items": {
        "description": "Show all registered props.",
        "example": "python theater_props.py list_items --category 'Costume'"
    },
    "add_scene": {
        "description": "Create a new scene that can borrow props.",
        "example": "python theater_props.py add_scene --name 'Act 1' --play 'Hamlet'"
    },
    "list_scenes": {
        "description": "Display all scenes.",
        "example": "python theater_props.py list_scenes"
    },
    "issue": {
        "description": "Give a prop from inventory to a scene.",
        "example": "python theater_props.py issue --item 'Wand' --scene 'Act 1'"
    },
    "return_item": {
        "description": "Return a prop from a scene back to inventory.",
        "example": "python theater_props.py return_item --item 'Wand' --scene 'Act 1'"
    },
    "help": {
        "description": "Show this help message.",
        "example": "python theater_props.py help"
    }
}
