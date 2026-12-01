# === Stage 48: Подкоманды изменения ===
# Project: TheaterProps
import argparse


def register_edit_parser(subparsers):
    subparsers.add_parser("edit", help="Edit an existing prop record")
    subparsers.add_parser("delete", help="Remove a prop or scene by id")
    subparsers.add_parser("report", help="Show a summary report of props and scenes")


def handle_edit(args, store):
    if args.id not in store.props:
        print(f"Prop {args.id} not found")
        return
    prop = store.props[args.id]
    if args.name:
        prop.name = args.name
    if args.category:
        prop.category = args.category
    if args.location:
        prop.location = args.location
    if args.condition:
        prop.condition = args.condition
    print(f"Prop {args.id} updated")


def handle_delete(args, store):
    if args.id in store.props:
        del store.props[args.id]
        print(f"Prop {args.id} deleted")
    elif args.id in store.scenes:
        del store.scenes[args.id]
        print(f"Scene {args.id} deleted")
    else:
        print(f"Item {args.id} not found")


def handle_report(args, store):
    print("Props report")
    for prop in store.props.values():
        print(f"  {prop.id}: {prop.name} ({prop.category}) - {prop.condition}")
    print("Scenes report")
    for scene in store.scenes.values():
        print(f"  {scene.id}: {scene.name}")


def build_extra_parser(parser):
    parser.add_argument("--id", required=True)
    parser.add_argument("--name")
    parser.add_argument("--category")
    parser.add_argument("--location")
    parser.add_argument("--condition")


def build_edit_parser(parser):
    sub = parser.add_subparsers(dest="command")
    edit = sub.add_parser("edit")
    edit.add_argument("--id", required=True)
    edit.add_argument("--name")
    edit.add_argument("--category")
    edit.add_argument("--location")
    edit.add_argument("--condition")
    edit.set_defaults(func=handle_edit)

    delete = sub.add_parser("delete")
    delete.add_argument("--id", required=True)
    delete.set_defaults(func=handle_delete)

    report = sub.add_parser("report")
    report.set_defaults(func=handle_report)


def build_edit_delete_report_parsers(parser):
    sub = parser.add_subparsers(dest="command")

    edit = sub.add_parser("edit")
    edit.add_argument("--id", required=True)
    edit.add_argument("--name")
    edit.add_argument("--category")
    edit.add_argument("--location")
    edit.add_argument("--condition")
    edit.set_defaults(func=handle_edit)

    delete = sub.add_parser("delete")
    delete.add_argument("--id", required=True)
    delete.set_defaults(func=handle_delete)

    report = sub.add_parser("report")
    report.set_defaults(func=handle_report)
