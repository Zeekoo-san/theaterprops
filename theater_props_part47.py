# === Stage 47: Подкоманды argparse ===
# Project: TheaterProps
import argparse

def build_item_parser(subparsers):
    item = subparsers.add_parser("item", help="Manage theater props")
    item_sub = item.add_subparsers(dest="item_command")

    add_item = item_sub.add_parser("add", help="Add a new prop")
    add_item.add_argument("--name", required=True, help="Prop name")
    add_item.add_argument("--category", required=True, help="Prop category")
    add_item.add_argument("--storage", required=True, help="Storage location")
    add_item.add_argument("--condition", required=True, help="Item condition")

    list_item = item_sub.add_parser("list", help="List all props")
    list_item.add_argument("--category", help="Filter by category")

    show_item = item_sub.add_parser("show", help="Show prop details")
    show_item.add_argument("--id", required=True, type=int, help="Prop identifier")

    return item


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        prog="theaterprops",
        description="Theater props management: items, scenes, issue and return."
    )
    parser.add_argument("--version", action="version", version="TheaterProps 1.0")

    subparsers = parser.add_subparsers(dest="command")

    scenes_parser = subparsers.add_parser("scene", help="Manage scenes")
    scenes_sub = scenes_parser.add_subparsers(dest="scene_command")
    scenes_parser.add_argument("--id", type=int, help="Scene identifier")

    build_item_parser(subparsers)

    return parser.parse_args(argv)
