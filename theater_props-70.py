# === Stage 70: Демонстрационный сценарий ===
# Project: TheaterProps
from theater_props.items import Item
from theater_props.checkouts import Checkout


def demo():
    stage_props = []
    stage_scenes = []

    sword = Item("Excalibur", "weapon", "armory", "good")
    crown = Item("Royal Crown", "regalia", "vault", "pristine")
    robe = Item("Royal Robe", "costume", "wardrobe", "worn")
    stage_props.append(sword)
    stage_props.append(crown)
    stage_props.append(robe)

    scene = {
        "name": "The Coronation",
        "act": 1,
        "props": ["Excalibur", "Royal Crown", "Royal Robe"],
    }
    stage_scenes.append(scene)

    checkout = Checkout(stage_props, stage_scenes)

    checkout.request("Royal Crown")
    checkout.issue("Royal Crown")
    checkout.request("Excalibur")
    checkout.issue("Excalibur")
    checkout.request("Royal Robe")
    checkout.issue("Royal Robe")

    checkout.report()
