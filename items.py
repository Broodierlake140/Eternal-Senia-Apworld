from __future__ import annotations

import logging
from typing import TYPE_CHECKING
from BaseClasses import Item, ItemClassification


if TYPE_CHECKING:
    from .world import EternalSeniaWorld
    
ITEM_NAME_TO_ID = {
    "Phantom Strike": 1,
    "Splash Leap": 2,
    "Fairy Attack": 3,
    "Eternity Burst": 4,
    "Health Elixir": 5,
    "Magic Elixir": 6,
    "Master Elixir": 7,
    "Broken Sword": 8,
    "Fine Wood": 9,
    "Broken Armor": 10,
    "Legendary Fairy Stone": 11,
    "Legendary Demon Stone": 12,
    "Legendary Sanctum Stone": 13,
    "Book of Defense I": 14,
    "Book of Defense II": 15,
    "Book of Defense III": 16,
    "Book of Evasion I": 17,
    "Book of Evasion II": 18,
    "Book of Evasion III": 19,
    "Blue Crystal": 20,
    "Score: the Other Side of Sorrow - part I": 21,
    "Score: the Other Side of Sorrow - part 2": 22,
    "Violet Crystal": 23,
    "Broken Cross Pendant": 24,
    "Two-Handed Sword": 25,
    "Warrior Armor": 26,
    "Warrior Glove": 27,
    "Warrior Cape": 28,
    "Cross Pendant": 29,
    "Health Ring": 30,
    "Health Neckless": 31,
    "Magic Bracelet": 32,
    "Magic Badge": 33,
    "Healing Ribbon": 34,
    "Magic Hat": 35,
    "Master Badge": 36,
    "Connection Test Item": 37,
    "Nothing": 0,
}

DEFAULT_ITEM_CLASSIFICATIONS = {
    "Phantom Strike": ItemClassification.progression,
    "Splash Leap": ItemClassification.progression,
    "Fairy Attack": ItemClassification.progression,
    "Eternity Burst": ItemClassification.useful,
    "Health Elixir": ItemClassification.useful,
    "Magic Elixir": ItemClassification.useful,
    "Master Elixir": ItemClassification.useful,
    "Broken Sword": ItemClassification.useful,
    "Fine Wood": ItemClassification.progression,
    "Broken Armor": ItemClassification.useful,
    "Legendary Fairy Stone": ItemClassification.progression,
    "Legendary Demon Stone": ItemClassification.progression,
    "Legendary Sanctum Stone": ItemClassification.progression,
    "Book of Defense I": ItemClassification.useful,
    "Book of Defense II": ItemClassification.useful,
    "Book of Defense III": ItemClassification.useful,
    "Book of Evasion I": ItemClassification.useful,
    "Book of Evasion II": ItemClassification.useful,
    "Book of Evasion III": ItemClassification.useful,
    "Blue Crystal": ItemClassification.progression,
    "Score: the Other Side of Sorrow - part I": ItemClassification.progression,
    "Score: the Other Side of Sorrow - part 2": ItemClassification.progression,
    "Violet Crystal": ItemClassification.useful,
    "Broken Cross Pendant": ItemClassification.progression,
    "Two-Handed Sword": ItemClassification.useful,
    "Warrior Armor": ItemClassification.progression,
    "Warrior Glove": ItemClassification.filler,
    "Warrior Cape": ItemClassification.filler,
    "Cross Pendant": ItemClassification.progression,
    "Health Ring": ItemClassification.useful,
    "Health Neckless": ItemClassification.useful,
    "Magic Bracelet": ItemClassification.useful,
    "Magic Badge": ItemClassification.useful,
    "Healing Ribbon": ItemClassification.useful,
    "Magic Hat": ItemClassification.useful,
    "Master Badge": ItemClassification.useful,
    "Connection Test Item": ItemClassification.filler,
    "Nothing": ItemClassification.filler,
}

class EternalSeniaItem(Item):
    game = "Eternal Senia"
    
def create_item_with_correct_classification(world: EternalSeniaWorld, name: str) -> EternalSeniaItem:
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]
    return EternalSeniaItem(name, classification, ITEM_NAME_TO_ID[name], world.player)

def get_random_filler_item_name(world: EternalSeniaWorld) -> str:
    rand = world.random.randint(1,99)
    if rand <= 33:
        return "Warrior Glove"
    elif rand <= 66:
        return "Warrior Cape"
    else:
        return "Nothing"

def create_all_items(world: EternalSeniaWorld) -> None:
    items = {
        "Phantom Strike": 1,
        "Splash Leap": 1,
        "Fairy Attack": 1,
        "Eternity Burst": 1,
        "Health Elixir": 9,
        "Magic Elixir": 7,
        "Master Elixir": 5,
        "Broken Sword": 1,
        "Fine Wood": 2,
        "Broken Armor": 1,
        "Legendary Fairy Stone": 4,
        "Legendary Demon Stone": 4,
        "Legendary Sanctum Stone": 4,
        "Book of Defense I": 4,
        "Book of Defense II": 4,
        "Book of Defense III": 4,
        "Book of Evasion I": 4,
        "Book of Evasion II": 4,
        "Book of Evasion III": 4,
        "Blue Crystal": 1,
        "Score: the Other Side of Sorrow - part I": 1,
        "Score: the Other Side of Sorrow - part 2": 1,
        "Violet Crystal": 3,
        "Broken Cross Pendant": 1,
        "Two-Handed Sword": 1,
        "Warrior Armor": 1,
        "Warrior Glove": 1,
        "Warrior Cape": 1,
        "Cross Pendant": 1,
        "Health Ring": 1,
        "Health Neckless": 1,
        "Magic Bracelet": 1,
        "Magic Badge": 1,
        "Healing Ribbon": 1,
        "Magic Hat": 1,
        "Master Badge": 1,
        "Nothing": 7
    }
    #1 Less Since Connection Test Item Is Created And Placed In World.py
    itempool: list[Item] = [
        #create_item_with_correct_classification(world, "Nothing")
        #Was just reminder on how to do
    ]
    for _ in items.keys():
        for i in range(items[_]):
            itempool.append(create_item_with_correct_classification(world, _))
    num_items = len(itempool)
    num_unfilled = len(world.multiworld.get_unfilled_locations(world.player))

    needed_items = num_unfilled - num_items
    
    
    
    itempool += [world.create_filler() for _ in range(needed_items)]
    
    world.multiworld.itempool += itempool
    
    if world.options.warriorarmor == 1:
        world.multiworld.early_items[world.player]["Warrior Armor"] = 1
    elif world.options.warriorarmor == 2:
        world.multiworld.local_early_items[world.player]["Warrior Armor"] = 1
    if world.options.two_handed_sword == 1:
        world.multiworld.early_items[world.player]["Two-Handed Sword"] = 1
    if world.options.two_handed_sword == 2:
        world.multiworld.local_early_items[world.player]["Two-Handed Sword"] = 1