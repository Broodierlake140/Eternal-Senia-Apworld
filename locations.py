from __future__ import annotations

import logging
from typing import TYPE_CHECKING
from dataclasses import dataclass

from rule_builder.rules import True_, Rule, Has, HasAny, HasAll, CanReachLocation
from BaseClasses import ItemClassification, Location

from . import items

if TYPE_CHECKING:
    from .world import EternalSeniaWorld


@dataclass
class EternalSeniaLocRule():
    loc: str
    rule: Rule



LOCATION_NAME_TO_ID = {
    #"None": 0,
    "Entrance Big Armor/Violet Sword Broken" : 1,
    "Two Handed Sword Pickup" : 2,
    "Violet Armor Broken" : 3,
    "Entrance Dragon Defeated" : 4,
    "Warrior Armor Chest" : 5,
    "Warrior Glove Chest" : 6,
    "Warrior Cape Chest" : 7,
    "Health Ring Chest" : 8,
    "King Slime Defeated" : 9,
    "Forest chest #1 Phantom Strike gap" : 10,
    "Phantom Strike tutorial" : 11,
    "King Evil Flower" : 12,
    "Crafting Tutorial" : 13,
    "Crafting Tutorial Done" : 14,
    "Forest chest #2 Stepping Stones" : 15,
    "Forest chest #3 Pink Flower" : 16,
    "King Sunny Mushroom" : 17,
    "Forest Facebook Admin" : 18,
    "King Snake defeated" : 19,
    "Forest cut down tree north" : 20,
    "Forest cut down tree south" : 21,
    "Forest chest #4 outside village" : 22,
    "Little Fairy joins party" : 23,
    "Forest chest #5 inside Village" : 24,
    "Splash Leap Tutorial" : 25,
    "Arcane Realm rare accessory chest" : 26,
    "Medusa defeated" : 27,
    "Forest chest #6 hidden in trees" : 28,
    "King Dragon defeated" : 29,
    "Forest Jack in the Chest" : 30,
    "Forest Slimey Bounty 1" : 31,
    "Forest Slimey Bounty 2" : 32,
    "Forest Slimey Bounty 3" : 33,
    "Forest Slimey Bounty 4" : 34,
    "Forest Slimey All Bounties Reward" : 35,
    "Forest Legendary Sheep" : 36,
    "Fairy Queen defeated" : 37,
    "Frontier chest #1 Fairy Gap" : 38,
    "Frontier Facebook Admin" : 39,
    "Elite Spell Caster" : 40,
    "Frontier chest #2 Phantom Gap" : 41,
    "Fairy Attack Tutorial" : 42,
    "Frontier chest # 3 Destructible Wall" : 43,
    "Winged Demon King" : 44,
    "Frontier chest Passage of Bravery (#4-7)" : 45,
    "Death Defeated" : 46,
    "Frontier Wisdom chest #1 (#4-7)" : 47,
    "Frontier Wisdom chest #2 (#4-7)" : 48,
    "Succubus Celith Defeated" : 49,
    "Little Fiary hole in wall chest (#4-7)" : 50,
    "King Succubus" : 51,
    "Force Realm rare acessory chest" : 52,
    "Warlock defeated" : 53,
    "Frontier encountered Mageleta" : 54,
    "Frontier chest #8 Candle Puzzle" : 55,
    "Frontier chest #9 Top of Tower" : 56,
    "Sickle Ghost King" : 57,
    "Frontier Jack in the Chest" : 58,
    "Frontier Slimey Bounty 1" : 59,
    "Frontier Slimey Bounty 2" : 60,
    "Frontier Slimey Bounty 3" : 61,
    "Frontier Slimey Bounty 4" : 62,
    "Frontier Slimey All Bounties Reward" : 63,
    "Frontier Legendary Sheep" : 64,
    "Demon Lord defeated" : 65,
    "Eternity Burst tutorial" : 66,
    "Cross Pendant broken" : 67,
    "Sanctum Facebook Admin" : 68,
    "Sanctum Senia's Wardrobe Sword blueprint" : 69,
    "Sanctum Senia's Wardrobe Armor blueprint" : 70,
    "Sanctum Mageleta's Wardrobe" : 71,
    "Sanctum Chapel Chest bottom right" : 72,
    "Sanctum Chapel Chest top right" : 73,
    "Sanctum Chapel chest top left" : 74,
    "Sanctum chapel Piano played" : 75,
    "High Sanctum Nun" : 76,
    "Sanctum chest #5 past yellow barrier" : 77,
    "Sanctum chest #6 Corridor" : 78,
    "Dark Angel King" : 79,
    "Sanctum Arcane Realm rare acessory chest" : 80,
    "Micheal defeated" : 81,
    "Sanctum chest #7 Confession 1" : 82,
    "Elite Sanctum Knight" : 83,
    "Sanctum chest #8 Confession 2" : 84,
    "Sanctum chest #9 Holy Chamber" : 85,
    "Cross Pendant repaired" : 86,
    "Sanctum Jack in the Chest" : 87,
    "Sanctum Legendary Sheep" : 88,
    "Sanctum Slimey bounty 1" : 89,
    "Sanctum Slimey bounty 2" : 90,
    "Sanctum Slimey bounty 3" : 91,
    "Sanctum Slimey bounty 4" : 92,
    "Sanctum Slimey all bounties reward" : 93,
    "Connection Test Chest" : 94,
}

loc_regions: dict[str, list[str]] = {
    #"Menu": [
        #"None",
    #],
    "Tower Entrance": [
        "Entrance Big Armor/Violet Sword Broken",
        "Two Handed Sword Pickup",
        "Violet Armor Broken",
        "Entrance Dragon Defeated",
        "Warrior Armor Chest",
        
        #Connection Test
        "Connection Test Chest",
    ],
    "Warrior Armor": [
        "Warrior Glove Chest",
        "Warrior Cape Chest",
        "Health Ring Chest",
        "King Slime Defeated",
        "Phantom Strike tutorial",
        "Crafting Tutorial",
        "Crafting Tutorial Done",
        "Forest chest #2 Stepping Stones",
        "Forest Facebook Admin",
        "Forest cut down tree north",
        "Forest cut down tree south",
        
        #Phantom Strike, Easier To Add Rule To Location Itself
        "Forest chest #1 Phantom Strike gap",
        
        #Splash Leap/Fairy Attack
        "Forest chest #3 Pink Flower",
    ],
    "Fine Wood" : [
        "Forest chest #4 outside village",
        "Little Fairy joins party",
        "Forest chest #5 inside Village",
        "Splash Leap Tutorial",
        "Arcane Realm rare accessory chest",
        "Medusa defeated",
        "Forest chest #6 hidden in trees",
        "Forest Slimey Bounty 1",
        "Forest Slimey Bounty 2",
        "Forest Slimey Bounty 3",
        "Forest Slimey Bounty 4",
        "Forest Slimey All Bounties Reward",
        "Fairy Queen defeated",
        
        #Kings
        "King Evil Flower",
        "King Sunny Mushroom",
        "King Snake defeated",
        "King Dragon defeated",
        
        #Jack
        "Forest Jack in the Chest",
        
        #Sheep,
        "Forest Legendary Sheep",
        
    ],
    "Frontier" : [
        #Frontier No Fairy Attack
        "Frontier Facebook Admin",

        #Frontier Phantom Attack No Fairy Attack
        "Frontier chest #2 Phantom Gap",

        #Frontier Elite Spell Caster
        "Elite Spell Caster",   
    ],
    "Frontier - Fairy Attack" : [
        "Frontier chest #1 Fairy Gap",
        "Fairy Attack Tutorial",
        "Winged Demon King",
        "Frontier chest Passage of Bravery (#4-7)",
        "Death Defeated",
        "Frontier Wisdom chest #1 (#4-7)",
        "Frontier Wisdom chest #2 (#4-7)",
        "Succubus Celith Defeated",
        "Little Fiary hole in wall chest (#4-7)",
        "King Succubus",
        "Force Realm rare acessory chest",
        "Warlock defeated",
        "Frontier encountered Mageleta",
        "Frontier chest #8 Candle Puzzle",
        "Frontier chest #9 Top of Tower",
        "Sickle Ghost King",
        "Frontier Slimey Bounty 1",
        "Frontier Slimey Bounty 2",
        "Frontier Slimey Bounty 3",
        "Frontier Slimey Bounty 4",
        "Frontier Slimey All Bounties Reward",
        "Demon Lord defeated",
        "Eternity Burst tutorial",
        "Cross Pendant broken",
        
        #Frontier Jack
        "Frontier Jack in the Chest",

        #Frontier Sheep
        "Frontier Legendary Sheep",
        
    ],
    "Sanctum" :[
        "Sanctum Facebook Admin",
        "Sanctum Senia's Wardrobe Sword blueprint",
        "Sanctum Senia's Wardrobe Armor blueprint",
        "Sanctum Mageleta's Wardrobe",
        "Sanctum Chapel Chest bottom right",
        
        #Blue Crystal, Why Bother Making A New Region For Two Locs
        "Sanctum Chapel Chest top right",
        "Sanctum Chapel chest top left",
        
    ],
    "Sanctum - Scores & Blue Crystal" : [
        "Sanctum chapel Piano played",
        "High Sanctum Nun",
        "Sanctum chest #6 Corridor",
        "Dark Angel King",
        "Sanctum Arcane Realm rare acessory chest",
        "Micheal defeated",
        "Sanctum chest #7 Confession 1",
        "Elite Sanctum Knight",
        "Sanctum chest #8 Confession 2",
        "Sanctum chest #9 Holy Chamber",
        "Sanctum Slimey bounty 1",
        "Sanctum Slimey bounty 2",
        "Sanctum Slimey bounty 3",
        "Sanctum Slimey bounty 4",
        "Sanctum Slimey all bounties reward",
        
        #Broken Cross Pendant
        "Sanctum chest #5 past yellow barrier",
        "Cross Pendant repaired",
        
        #Sanctum Jack
        "Sanctum Jack in the Chest",
        
        #Sanctum Sheep
        "Sanctum Legendary Sheep",
    ],

    
}

location_rules = [
    EternalSeniaLocRule("Connection Test Chest", Has("Connection Test Item")),
    
    #Forest
    EternalSeniaLocRule("Forest chest #1 Phantom Strike gap", Has("Phantom Strike")),
    EternalSeniaLocRule("Forest chest #3 Pink Flower", HasAny("Splash Leap", "Fairy Attack")),
    
    #Frontier
    EternalSeniaLocRule("Frontier chest #2 Phantom Gap", Has("Phantom Strike")),
    EternalSeniaLocRule("Elite Spell Caster", (Has("Fairy Attack") | Has("Fine Wood", 2) | HasAll("Score: the Other Side of Sorrow - part I", "Score: the Other Side of Sorrow - part 2", "Blue Crystal")) ),
    
    #Sanctum
    EternalSeniaLocRule("Sanctum Chapel Chest top right", Has("Blue Crystal")),
    EternalSeniaLocRule("Sanctum Chapel chest top left", Has("Blue Crystal")),
    EternalSeniaLocRule("Sanctum chest #5 past yellow barrier", Has("Broken Cross Pendant")),
    EternalSeniaLocRule("Cross Pendant repaired", Has("Broken Cross Pendant")),

    #Jacks
    EternalSeniaLocRule("Forest Jack in the Chest", (CanReachLocation("Forest chest #1 Phantom Strike gap") & CanReachLocation("Forest chest #3 Pink Flower"))),
    EternalSeniaLocRule("Frontier Jack in the Chest", (CanReachLocation("Frontier chest #2 Phantom Gap"))),
    EternalSeniaLocRule("Sanctum Jack in the Chest", CanReachLocation("Sanctum chest #5 past yellow barrier")),

    #Sheep,
    EternalSeniaLocRule("Forest Legendary Sheep", Has("Legendary Fairy Stone", 4)),
    EternalSeniaLocRule("Frontier Legendary Sheep", Has("Legendary Demon Stone", 4)),
    EternalSeniaLocRule("Sanctum Legendary Sheep", Has("Legendary Sanctum Stone", 4)),
    
]

class EternalSeniaLocation(Location):
    game = "Eternal Senia"


def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}
def create_all_locations(world: EternalSeniaWorld) -> None:
    create_locations(world)
    create_events(world)

def create_events(world: EternalSeniaWorld) -> None:
    region = world.get_region("Sanctum - Scores & Blue Crystal")
    region.add_event("Eternal Mageleta defeated", "Eternal Mageleta defeated", location_type=EternalSeniaLocation, item_type=items.EternalSeniaItem)
    world.set_completion_rule(CanReachLocation("Eternal Mageleta defeated"))

def create_locations(world: EternalSeniaWorld) -> None:
    for reg in loc_regions.keys():
        locs = []
        region = world.get_region(reg)
        for loc in loc_regions[reg]:
            logging.info("Locs")
            logging.info(loc)
            locs.append(loc)
        logging.info(locs)
        region.add_locations(get_location_names_with_ids(locs), EternalSeniaLocation)
    world.set_completion_rule(Has("Eternal Mageleta defeated"))

    
